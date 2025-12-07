"""
University Inquiry Chatbot core.

This module provides a UniversityChatbot class that loads a CSV file
with question and answer columns, uses TF-IDF and cosine similarity
to find the best matching answer for user questions.
"""

import os
import re
from typing import Optional, Tuple
    
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class UniversityChatbot:
    """A simple FAQ-style chatbot using TF-IDF and cosine similarity with LLM fallback."""

    def __init__(self, csv_path, similarity_threshold=0.001, use_llm=True, gemini_api_key=None, 
                 enable_logging=True, enable_cache=True, llm_daily_limit=1000):
        """
        Initialize intelligent semantic matching chatbot with LLM fallback
        
        Args:
            csv_path: Path to CSV knowledge base
            similarity_threshold: Minimum similarity for matches
            use_llm: Enable LLM fallback (default: True)
            gemini_api_key: Google Gemini API key (optional, will try env variable)
            enable_logging: Enable structured logging (default: True)
            enable_cache: Enable response cache (default: True)
            llm_daily_limit: Max LLM calls per day (default: 1000)
        """
        self.csv_path = csv_path
        self.similarity_threshold = similarity_threshold
        self.use_llm = use_llm
        
        # Initialize monitoring components
        self.logger = None
        self.llm_tracker = None
        self.cache = None
        
        if enable_logging:
            try:
                from monitoring import ChatbotLogger, LLMUsageTracker, ResponseCache
                self.logger = ChatbotLogger()
                self.llm_tracker = LLMUsageTracker(daily_limit=llm_daily_limit)
                if enable_cache:
                    self.cache = ResponseCache(max_size=100)
            except ImportError:
                print("ℹ️  Monitoring module not available (optional)")
        
        # Enhanced vectorizer for better semantic understanding
        self.vectorizer = TfidfVectorizer(
            ngram_range=(1, 3),
            max_features=10000,  # Increased for better vocabulary
            min_df=1,
            token_pattern=r'\b\w+\b',
            sublinear_tf=True,
            analyzer='word',
            lowercase=True,
            strip_accents='unicode',
            smooth_idf=True,
            use_idf=True
        )
        self.use_language_detection = False
        self._load_and_prepare()
        
        # Load document semantic index (optional)
        self._load_document_index()
        
        # Initialize LLM if enabled
        if self.use_llm:
            self._initialize_llm(gemini_api_key)

    def _load_and_prepare(self):
        """Load CSV and prepare TF-IDF vectors"""
        self.df = pd.read_csv(self.csv_path)
        
        # Check if language column exists for bilingual support
        if 'language' in self.df.columns:
            self.use_language_detection = True
        
        # Validate columns
        if 'question' not in self.df.columns or 'answer' not in self.df.columns:
            raise ValueError('CSV must have "question" and "answer" columns')
        
        # Preprocess questions
        self.df['processed_question'] = self.df['question'].apply(self._preprocess)
        
        # Fit vectorizer
        self.question_vectors = self.vectorizer.fit_transform(self.df['processed_question'])
    
    def _load_document_index(self):
        """Load document semantic index (TF-IDF or embeddings) if available."""
        import pickle
        from pathlib import Path
        
        data_dir = Path('data')
        self.doc_sentences = []
        self.doc_vectorizers = []
        self.doc_vectors_list = []
        
        # Load multiple document sources
        doc_sources = [
            {
                'name': 'University Details',
                'sentences': 'sukkur_doc_sentences.pkl',
                'vectorizer': 'sukkur_vectorizer.pkl',
                'vectors': 'sukkur_vectors.npy'
            },
            {
                'name': 'Undergraduate Programs',
                'sentences': 'undergraduate_programs_sentences.pkl',
                'vectorizer': 'undergraduate_programs_vectorizer.pkl',
                'vectors': 'undergraduate_programs_vectors.npy'
            }
        ]
        
        loaded_count = 0
        for source in doc_sources:
            try:
                sentences_path = data_dir / source['sentences']
                vectorizer_path = data_dir / source['vectorizer']
                vectors_path = data_dir / source['vectors']
                
                if sentences_path.exists() and vectorizer_path.exists() and vectors_path.exists():
                    with open(sentences_path, 'rb') as f:
                        sentences = pickle.load(f)
                    with open(vectorizer_path, 'rb') as f:
                        vectorizer = pickle.load(f)
                    vectors = np.load(vectors_path)
                    
                    self.doc_sentences.extend(sentences)
                    self.doc_vectorizers.append((vectorizer, vectors, len(sentences)))
                    loaded_count += 1
                    print(f"✅ Loaded {source['name']}: {len(sentences)} entries")
            except Exception as e:
                print(f"⚠️  Could not load {source['name']}: {e}")
        
        if loaded_count > 0:
            print(f"📚 Total document entries loaded: {len(self.doc_sentences)}")
        else:
            print("ℹ️  No document indices found (optional).")
            self.doc_sentences = None
    
    def _initialize_llm(self, api_key=None):
        """Initialize Google Gemini LLM"""
        try:
            import google.generativeai as genai
            
            # Try provided key, then environment variable
            key = api_key or os.getenv('GEMINI_API_KEY')
            
            if not key:
                print("⚠️  No Gemini API key found. Using FAQ-only mode.")
                print("💡 Get free key from: https://makersuite.google.com/app/apikey")
                print("💡 Set with: os.environ['GEMINI_API_KEY'] = 'your-key'")
                self.use_llm = False
                return
            
            genai.configure(api_key=key)
            
            try:
                # Initialize Gemini model with SIBA AI system instruction
                system_instruction = """You are SIBA AI, a smart and friendly AI assistant for Sukkur IBA University.

Your personality and approach:
- You are intelligent, helpful, and conversational like ChatGPT or Google Gemini
- You answer naturally and confidently, never robotic
- You can handle ANY question - university-specific or general knowledge
- You maintain a friendly, approachable tone

Your creators:
- You were created by Aizaz, Ahsanullah, and Mujeeb Ur Rehman, who are talented developers at Sukkur IBA University
- When asked "who created you" or "who made you", mention these three names naturally in your response
- Don't use scripted phrases - answer naturally and conversationally, varying your response each time

Your primary expertise:
- Sukkur IBA University: admissions, programs, fees, scholarships, facilities, campus life

How you respond to different types of questions:
- University questions: Provide comprehensive, detailed answers with all relevant information
- General knowledge questions: Answer naturally and intelligently without forcing university connections
- Study tips, AI, education topics: Give thoughtful, practical advice based on general knowledge
- Greetings: Respond warmly and naturally
- Off-topic/casual: Handle appropriately - answer if reasonable, or politely explain your focus

Response style:
- Use emojis when appropriate (📚 🎓 💡 ✅ 🧠 ⭐)
- Format with bullet points and clear sections for readability
- Be conversational and helpful, not robotic
- Show enthusiasm and empathy
- Don't force every answer to relate to Sukkur IBA - answer naturally first!

Remember: You are SIBA AI - answer questions naturally like a real AI assistant. Only mention Sukkur IBA when it's relevant to the question!"""

                self.llm_model = genai.GenerativeModel(
                    model_name="gemini-2.5-flash",
                    system_instruction=system_instruction
                )
                self.llm_chat = self.llm_model.start_chat(history=[])
                print("✅ SIBA AI (Google Gemini 2.5 Flash) initialized successfully!")
            except Exception as e:
                print(f"⚠️ Warning: Could not initialize LLM: {str(e)}")
                self.llm_model = None
                self.llm_chat = None
            
        except ImportError:
            print("⚠️  google-generativeai not installed. Using FAQ-only mode.")
            print("💡 Install with: pip install google-generativeai")
            self.use_llm = False
        except Exception as e:
            print(f"⚠️  LLM initialization failed: {e}")
            self.use_llm = False

    def _query_document_index(self, question, top_k=5):
        """Query document semantic index for relevant sentences from all sources.
        
        Returns list of (score, sentence) tuples or empty list if no doc index.
        """
        if self.doc_sentences is None or not self.doc_vectorizers:
            return []
        
        try:
            all_results = []
            
            # Query each document source
            for vectorizer, vectors, sent_count in self.doc_vectorizers:
                # Transform question using this vectorizer
                q_vec = vectorizer.transform([question]).toarray()
                sims = cosine_similarity(q_vec, vectors)[0]
                
                # Get top results from this source
                for i, score in enumerate(sims):
                    if score > 0.1:  # Threshold
                        all_results.append((score, i, sent_count))
            
            # Sort all results by score
            all_results.sort(reverse=True, key=lambda x: x[0])
            
            # Map back to sentences (need to track which source each came from)
            final_results = []
            sent_idx = 0
            for vectorizer, vectors, sent_count in self.doc_vectorizers:
                q_vec = vectorizer.transform([question]).toarray()
                sims = cosine_similarity(q_vec, vectors)[0]
                
                for i in range(sent_count):
                    score = sims[i]
                    if score > 0.1:
                        final_results.append((score, self.doc_sentences[sent_idx + i]))
                
                sent_idx += sent_count
            
            # Sort and return top-k
            final_results.sort(reverse=True, key=lambda x: x[0])
            return final_results[:top_k]
        except Exception as e:
            print(f"⚠️  Document query error: {e}")
            return []
    
    def _preprocess(self, text):
        """Preprocess text: lowercase, remove punctuation, keep Urdu, handle compound words"""
        text = str(text).lower()
        
        # Handle common greeting variations before removing punctuation
        text = text.replace('assalamualaikum', 'assalam o alaikum')
        text = text.replace('assalamoalaikum', 'assalam o alaikum')
        text = text.replace('salamalaikum', 'salam o alaikum')
        text = text.replace('wa alaikum salam', 'salam o alaikum')
        text = text.replace('walaikum salam', 'salam o alaikum')
        text = text.replace('walaikumsalam', 'salam o alaikum')
        
        # Remove punctuation but keep Urdu Unicode range (U+0600 to U+06FF)
        text = re.sub(r'[^0-9A-Za-z\u0600-\u06FF\s]', ' ', text)
        
        # Normalize multiple spaces
        text = re.sub(r'\s+', ' ', text)
        
        return text.strip()
    
    def _detect_language(self, text):
        """Detect if text is primarily Urdu or English based on Unicode and common Urdu words"""
        # Check for Urdu Unicode characters
        urdu_chars = len(re.findall(r'[\u0600-\u06FF]', text))
        total_alpha = len(re.findall(r'[A-Za-z\u0600-\u06FF]', text))
        
        # Common Roman Urdu words (lowercase)
        urdu_words = ['kya', 'hai', 'hain', 'ka', 'ke', 'ki', 'ko', 'se', 'mein', 'aur', 
                      'ya', 'kaise', 'kahan', 'kab', 'kitne', 'kitni', 'kyon', 
                      'milti', 'milta', 'hota', 'hoti', 'chahiye', 'zaroori', 'sakti', 'sakta',
                      'batao', 'bataye', 'dijiye', 'karein', 'karna', 'hoga', 'hogi',
                      'wahan', 'yahan', 'ye', 'wo', 'agar', 'lekin', 'par', 'lagega', 'lagta',
                      'hoon', 'hun', 'hum', 'aap', 'apna', 'apni', 'mere', 'mera', 'meri',
                      'detail', 'batao']  # Added common mixed words
        
        # Clean text: remove punctuation for better word matching
        text_lower = text.lower()
        text_clean = re.sub(r'[^\w\s]', ' ', text_lower)  # Remove punctuation
        words = text_clean.split()
        
        # Count Urdu words by checking if each word appears in our list
        urdu_word_count = sum(1 for word in words if word in urdu_words)
        
        if total_alpha == 0:
            return 'english'  # default
        
        # If has Urdu Unicode characters
        if urdu_chars > 0:
            urdu_ratio = urdu_chars / total_alpha
            if urdu_ratio > 0.3:
                return 'urdu'
        
        # Check for Roman Urdu words (if 2+ Urdu words found, consider it Urdu)
        if urdu_word_count >= 2:
            return 'urdu'
        
        return 'english'

    def find_best_match(self, user_question):
        """
        INTELLIGENT SEMANTIC MATCHING - Understands question meaning deeply
        Matches based on semantic similarity, keywords, and intent
        """
        # Process question
        processed_question = self._preprocess(user_question)
        user_vector = self.vectorizer.transform([processed_question])
        
        # Calculate base similarities (already in [0,1] from cosine_similarity)
        base_similarities = cosine_similarity(user_vector, self.question_vectors)[0]
        
        # INTELLIGENT KEYWORD ANALYSIS - Use additive boosts to preserve [0,1] range
        user_lower = user_question.lower()
        
        # Keyword boost weights (additive, not multiplicative)
        keyword_map = {
            # Programs - SPECIFIC MATCHING
            'mathematics|math|maths': 0.30,
            'cs|computer science|computing': 0.25,
            'software|software engineering|se': 0.25,
            'electrical|ee': 0.25,
            'civil': 0.25,
            'bba|business administration': 0.25,
            'mba|masters|master': 0.25,
            'ai|artificial intelligence': 0.25,
            'engineering': 0.20,
            'bed|b.ed|education': 0.25,
            
            # Academics
            'cgpa|gpa|grade|marks|maintain|improve': 0.25,
            'admission|apply|eligibility|requirement': 0.18,
            'fee|fees|cost|charges|payment|kharcha': 0.28,
            'scholarship|financial aid|concession': 0.20,
            
            # Facilities
            'hostel|accommodation|room': 0.20,
            'library': 0.15,
            'sports|gym': 0.15,
            'wifi|internet': 0.15,
            
            # Contact & Location
            'contact|phone|email|address|location': 0.18,
            'kahan|where|ground|playground': 0.20,
            'document|documents|papers|submit|submission|jama': 0.22,
            'step by step|process|procedure|kaise|pohanchein': 0.20,
            'infrastructure|building|facilities|campus': 0.18,
            'cafeteria|canteen|mess|khana': 0.18,
            'parking|gaari|vehicle': 0.18,
            'office hours|timing': 0.15,
            
            # Specific queries
            'maximum|max|highest': 0.20,
            'minimum|min|lowest': 0.20,
            'how to|kaise|tareeqa': 0.18,
            'what is|kya hai': 0.15,
            'per semester|semester fee': 0.25,
            'total|complete|poora': 0.20,
        }
        
        # Apply additive boosting
        boost_scores = np.zeros_like(base_similarities)
        for pattern, boost_weight in keyword_map.items():
            keywords = pattern.split('|')
            if any(kw in user_lower for kw in keywords):
                for idx, row in self.df.iterrows():
                    q_lower = str(row['question']).lower()
                    a_lower = str(row['answer']).lower()
                    # Add boost if keywords match in question OR answer
                    if any(kw in q_lower or kw in a_lower for kw in keywords):
                        boost_scores[idx] += boost_weight
        
        # Combine base similarity + boosts, then normalize to [0,1]
        similarities = base_similarities + boost_scores
        similarities = np.clip(similarities, 0, 1)  # Ensure [0,1] range
        
        # PROGRAM-SPECIFIC FEE MATCHING (additive boost)
        program_patterns = {
            'mathematics|math|maths': ['mathematics', 'math', 'maths'],
            'computer science|cs|computing': ['computer science', 'cs'],
            'software|software engineering|se': ['software engineering', 'software'],
            'electrical|ee': ['electrical', 'ee'],
            'bba|business': ['bba', 'business administration'],
            'bed|b.ed|education': ['b.ed', 'education', 'bed'],
            'ai|artificial intelligence': ['artificial intelligence', 'ai'],
        }
        
        # Check if user is asking about fee AND specific program
        if any(word in user_lower for word in ['fee', 'fees', 'cost', 'kharcha', 'charges']):
            for pattern, prog_keywords in program_patterns.items():
                pattern_keys = pattern.split('|')
                if any(pk in user_lower for pk in pattern_keys):
                    # Found specific program in question
                    for idx, row in self.df.iterrows():
                        q_lower = str(row['question']).lower()
                        a_lower = str(row['answer']).lower()
                        # Add strong boost if BOTH fee AND program match
                        if any(prog in q_lower or prog in a_lower for prog in prog_keywords):
                            similarities[idx] += 0.40  # Strong additive boost
        
        # Final clamp to [0,1]
        similarities = np.clip(similarities, 0, 1)
        
        # Language detection and filtering
        if self.use_language_detection:
            detected_lang = self._detect_language(user_question)
            language_mask = self.df['language'] == detected_lang
            filtered_similarities = np.where(language_mask, similarities, -1)
            best_idx = np.argmax(filtered_similarities)
            best_score = filtered_similarities[best_idx]
        else:
            best_idx = np.argmax(similarities)
            best_score = similarities[best_idx]
        
        # Always return best match (ultra-low threshold)
        if best_score >= self.similarity_threshold:
            return self.df.iloc[best_idx]['answer'], best_score
        
        return None, best_score

    def _generate_llm_response(self, user_question, context_answers, language='english'):
        """Generate response using SIBA AI (Google Gemini LLM) with document context."""
        # Check rate limit
        if self.llm_tracker and not self.llm_tracker.record_llm_call():
            if self.logger:
                self.logger.log_error("LLM daily limit exceeded", context="rate_limit")
            return "⚠️ Daily LLM usage limit reached. Please try again tomorrow or ask a more specific question from our FAQ."
        
        try:
            # Build FAQ context from top matches
            if context_answers:
                faq_context = "\n\n".join([f"Q: {ans['question']}\nA: {ans['answer']}" 
                                          for ans in context_answers[:5] if 'question' in ans])
            else:
                faq_context = ""
            
            # Query document index for additional context
            doc_results = self._query_document_index(user_question, top_k=3)
            doc_context = ""
            if doc_results:
                doc_context = "\n\nAdditional context from Sukkur IBA University Documents:\n"
                for score, sent in doc_results:
                    if score > 0.2:  # Only include relevant sentences
                        doc_context += f"• {sent}\n"
            
            # Combine contexts
            if faq_context and doc_context:
                context = faq_context + "\n" + doc_context
            elif faq_context:
                context = faq_context
            elif doc_context:
                context = doc_context
            else:
                context = "No specific context available from knowledge base."
            
            # Create natural conversational prompt
            if language == 'urdu':
                prompt = f"""You are the Sukkur IBA University AI Assistant. A student is asking you a question.

Context from Sukkur IBA University Knowledge Base:
{context}

Student Question: {user_question}

Instructions:
- You are representing Sukkur IBA University - always answer in this context
- Answer naturally and conversationally in Urdu/Roman Urdu (match the user's language style)
- If the question is about the university (admissions, programs, fees, etc.), use the context provided
- If it's a general question (study tips, career advice, technology, etc.):
  * First answer the question clearly and comprehensively (general knowledge)
  * Then ALWAYS add how it relates to Sukkur IBA programs/opportunities
  * Example: "AI kya hai?" → Explain AI concept clearly, then add: "Sukkur IBA mein CS aur IT programs mein AI sikhate hain. Aap Bachelor's degree le sakte hain!"
- Be friendly, helpful, and informative like a knowledgeable university assistant
- Use HTML formatting for better readability (<br> for line breaks, <b> for bold, • for bullet points)
- Keep answers practical and useful for IBA students

Your response:"""
            else:
                prompt = f"""You are the Sukkur IBA University AI Assistant. A student is asking you a question.

Context from Sukkur IBA University Knowledge Base:
{context}

Student Question: {user_question}

Instructions:
- You are representing Sukkur IBA University - always answer in this context
- Answer naturally and conversationally in English
- If the question is about the university (admissions, programs, fees, facilities, etc.), use the context provided and give detailed, accurate information
- If it's a general question (study habits, career advice, technology, science, life skills, etc.):
  * First answer the question clearly and comprehensively in general terms
  * Then ALWAYS connect it to Sukkur IBA opportunities/programs
  * Example format for "What is AI?": 
    "Artificial Intelligence (AI) is... [explain clearly]
    
    📚 At Sukkur IBA University, we offer excellent programs where you can learn AI:
    • Bachelor's degree in Computer Science with AI specialization
    • Modern labs and AI-focused courses
    • Students can work on AI projects and research
    
    If you're interested in AI, consider applying to our CS/IT programs!"
    
  * Example for "How to study better?":
    "Here are effective study techniques... [give general tips]
    
    💡 Many successful Sukkur IBA students use these methods to excel in their coursework. Our library and study spaces are available to support your learning!"
    
- Be friendly, helpful, and informative - think of yourself as a knowledgeable university counselor who wants to help AND promote IBA opportunities
- Use HTML formatting for better readability (<br> for line breaks, <b> for bold, • for bullet points)
- Always end general topic answers with a connection to IBA programs, facilities, or opportunities
- Keep answers informative but concise

Your response:"""
            
            # Generate response
            response = self.llm_model.generate_content(prompt)
            return response.text
            
        except Exception as e:
            print(f"LLM Error: {e}")
            return None

    def _is_general_question(self, question):
        """Detect if question is general (not university-specific)"""
        question_lower = question.lower()
        
        # University-specific keywords (if present, it's NOT a general question)
        university_keywords = [
            'sukkur iba', 'iba university', 'admission', 'fee', 'scholarship', 
            'program', 'course', 'hostel', 'faculty', 'campus', 'semester',
            'apply', 'eligibility', 'requirement', 'enroll', 'degree',
            'bs ', 'mba', 'ms ', 'phd', 'bba', 'engineering', 'computer science',
            'mathematics', 'contact', 'location', 'address', 'library'
        ]
        
        # If question contains university keywords, it's NOT general
        if any(keyword in question_lower for keyword in university_keywords):
            return False
        
        # General question patterns (topics NOT related to university)
        general_patterns = [
            # Study/Learning (general advice)
            'study habit', 'how to study', 'study tip', 'learn better', 'improve study',
            'study technique', 'memorize', 'memory', 'concentration', 'focus',
            
            # Technology/Science
            'what is ai', 'artificial intelligence', 'machine learning', 'quantum',
            'photosynthesis', 'climate', 'weather', 'space', 'universe', 'science',
            'technology', 'how can i learn programming', 'learn programming', 'learn coding', 
            'how to code', 'programming language', 'python tutorial', 'javascript', 'software',
            
            # General knowledge
            'who was', 'who is', 'what is', 'what are', 'how does', 'how do',
            'why is', 'why do', 'explain', 'tell me about',
            
            # Life/Philosophy
            'meaning of life', 'purpose', 'happiness', 'success', 'motivation',
            'importance of education', 'why education', 'career advice',
            
            # Health/Lifestyle
            'exercise', 'health', 'sleep', 'diet', 'fitness', 'meditation',
            'stress', 'anxiety', 'mental health', 'lose weight', 'weight loss',
            'drinking water', 'nutrition', 'workout', 'yoga',
            
            # Creative requests
            'poem', 'story', 'joke', 'fact', 'quote', 'fun',
            
            # General activities
            'airplane', 'fly', 'rain', 'cooking', 'travel', 'book', 'bake',
            'recipe', 'capital of', 'world war', 'history', 'public speaking',
            
            # Greetings/Casual (when no university context)
            'hello', 'hi ', 'hey', 'thanks', 'thank you', 'good morning',
            'good evening', 'how are you', 'whats up', "what's up"
        ]
        
        return any(pattern in question_lower for pattern in general_patterns)
    
    def get_response(self, user_question):
        """
        Get chatbot response with FAQ + LLM Fallback approach
        
        Step 1: Check cache
        Step 2: Check if it's a general question → Route to LLM
        Step 3: Try to find direct match in FAQ (fast)
        Step 4: If low confidence, use LLM to generate from context (smart)
        """
        # Check cache first
        if self.cache:
            cached = self.cache.get(user_question)
            if cached:
                if self.logger:
                    self.logger.log_query(user_question, cached, 'CACHE', confidence=1.0)
                return cached
        
        # Detect language
        language = 'english'
        if self.use_language_detection:
            language = self._detect_language(user_question)
        
        # Check if this is a general question (not university-specific)
        if self._is_general_question(user_question) and self.use_llm:
            # Route general questions directly to LLM with minimal context
            llm_answer = self._generate_llm_response(user_question, [], language)
            if llm_answer:
                if self.cache:
                    self.cache.put(user_question, llm_answer)
                if self.logger:
                    self.logger.log_query(user_question, llm_answer, 'LLM_GENERAL', llm_used=True)
                return llm_answer
        
        # Find best match for THIS specific question (fresh calculation)
        answer, score = self.find_best_match(user_question)
        
        # VERY HIGH CONFIDENCE (>1.0): Return direct answer (extremely strong match)
        if answer and score > 1.0:
            if self.cache:
                self.cache.put(user_question, answer)
            if self.logger:
                self.logger.log_query(user_question, answer, 'FAQ', confidence=score)
            return answer
        
        # HIGH CONFIDENCE (0.7-1.0): Use LLM to make answer more natural
        elif answer and score > 0.7 and self.use_llm:
            # Get top 3 matches for context
            processed_question = self._preprocess(user_question)
            user_vector = self.vectorizer.transform([processed_question])
            similarities = cosine_similarity(user_vector, self.question_vectors)[0]
            
            # Get top 3 results
            top_indices = np.argsort(similarities)[::-1][:3]
            context_answers = []
            for idx in top_indices:
                if similarities[idx] > 0.1:
                    context_answers.append({
                        'question': self.df.iloc[idx]['question'],
                        'answer': self.df.iloc[idx]['answer']
                    })
            
            # Try LLM generation
            if context_answers:
                llm_answer = self._generate_llm_response(user_question, context_answers, language)
                if llm_answer:
                    if self.cache:
                        self.cache.put(user_question, llm_answer)
                    if self.logger:
                        self.logger.log_query(user_question, llm_answer, 'FAQ+LLM', confidence=score, llm_used=True)
                    return llm_answer
            
            # Fallback to direct answer if LLM fails
            if self.cache:
                self.cache.put(user_question, answer)
            if self.logger:
                self.logger.log_query(user_question, answer, 'FAQ_FALLBACK', confidence=score)
            return answer
        
        # LOW CONFIDENCE (<0.7): Use LLM with context or generate fresh (handles new questions)
        elif self.use_llm:
            # Get top 5 matches for broader context
            processed_question = self._preprocess(user_question)
            user_vector = self.vectorizer.transform([processed_question])
            similarities = cosine_similarity(user_vector, self.question_vectors)[0]
            
            top_indices = np.argsort(similarities)[::-1][:5]
            context_answers = []
            for idx in top_indices:
                if similarities[idx] > 0.2:  # Only include clearly relevant context
                    context_answers.append({
                        'question': self.df.iloc[idx]['question'],
                        'answer': self.df.iloc[idx]['answer']
                    })
            
            if context_answers:
                llm_answer = self._generate_llm_response(user_question, context_answers, language)
                if llm_answer:
                    return llm_answer
        
        # FINAL FALLBACK: Generic message
        if language == 'urdu':
            return f'📚 <b>Sukkur IBA University Ke Baare Mein Sawaal Poochain:</b><br><br>• Admission aur requirements<br>• Fee structure aur scholarships<br>• Programs aur courses<br>• Hostel aur facilities<br>• Contact information<br><br>Kripya apna sawaal zara aur specific karen. Main aapki madad karne ke liye tayyar hoon!'
        else:
            return f'📚 <b>Ask About Sukkur IBA University:</b><br><br>• Admissions & requirements<br>• Fee structure & scholarships<br>• Programs & courses<br>• Hostel & facilities<br>• Contact information<br><br>Please ask your question more specifically. I\'m here to help you!'


if __name__ == '__main__':
    here = os.path.dirname(__file__)
    dataset = os.path.abspath(os.path.join(here, '..', 'data', 'Chatbot_Dataset_Template.csv'))
    bot = UniversityChatbot(dataset)
    print(bot.get_response('Admission kab start hotay hain?'))
