"""
RAG-based Chatbot for Unlimited Questions
Handles ANY question about Sukkur IBA University

Features:
- Vector search using sentence transformers
- Semantic understanding
- Free to use (no API needed for basic version)
- Bilingual support (English/Urdu)
"""

import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import os


class RAGChatbot:
    """
    Advanced RAG-based chatbot that can answer unlimited questions
    by searching through knowledge base semantically
    """
    
    def __init__(self, knowledge_base_paths, use_llm=False, api_key=None):
        """
        Initialize RAG chatbot
        
        Args:
            knowledge_base_paths: List of CSV file paths to load
            use_llm: Whether to use LLM for generation (requires API key)
            api_key: OpenAI or Gemini API key (optional)
        """
        print("🚀 Initializing RAG Chatbot...")
        
        # Load embedding model (runs locally, free)
        print("📥 Loading embedding model...")
        self.embedder = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Load knowledge base
        print("📚 Loading knowledge base...")
        self.knowledge_base = self._load_knowledge_base(knowledge_base_paths)
        
        # Create embeddings for all documents
        print("🔍 Creating embeddings...")
        self.document_embeddings = self._create_embeddings()
        
        # LLM settings
        self.use_llm = use_llm
        self.api_key = api_key
        
        if use_llm and api_key:
            self._initialize_llm()
        
        print("✅ RAG Chatbot ready!")
    
    def _load_knowledge_base(self, paths):
        """Load all knowledge base CSV files"""
        all_data = []
        
        for path in paths:
            if os.path.exists(path):
                df = pd.read_csv(path)
                
                # Create document from Q&A pairs
                for _, row in df.iterrows():
                    # Combine question and answer as context
                    if 'question' in df.columns and 'answer' in df.columns:
                        doc = {
                            'question': str(row['question']),
                            'content': f"Q: {row['question']}\nA: {row['answer']}",
                            'answer': str(row['answer']),
                            'language': row.get('language', 'english'),
                            'source': os.path.basename(path)
                        }
                    else:
                        # Direct content
                        doc = {
                            'content': str(row.get('content', '')),
                            'answer': str(row.get('content', '')),
                            'language': row.get('language', 'english'),
                            'source': os.path.basename(path)
                        }
                    
                    all_data.append(doc)
                
                print(f"  ✓ Loaded {len(df)} entries from {os.path.basename(path)}")
            else:
                print(f"  ⚠️  File not found: {path}")
        
        return pd.DataFrame(all_data)
    
    def _create_embeddings(self):
        """Create embeddings for all documents"""
        # Use content for embedding
        contents = self.knowledge_base['content'].tolist()
        
        # Create embeddings
        embeddings = self.embedder.encode(
            contents,
            show_progress_bar=True,
            batch_size=32
        )
        
        return embeddings
    
    def _initialize_llm(self):
        """Initialize LLM (OpenAI or Gemini)"""
        try:
            # Try Google Gemini first (free!)
            import google.generativeai as genai
            genai.configure(api_key=self.api_key)
            self.llm = genai.GenerativeModel('gemini-pro')
            self.llm_type = 'gemini'
            print("✓ Using Google Gemini")
        except:
            # Fallback to OpenAI
            try:
                import openai
                openai.api_key = self.api_key
                self.llm = openai
                self.llm_type = 'openai'
                print("✓ Using OpenAI")
            except:
                print("⚠️  LLM initialization failed, using simple mode")
                self.use_llm = False
    
    def search(self, question, top_k=5, language=None):
        """
        Search for relevant documents
        
        Args:
            question: User question
            top_k: Number of results to return
            language: Filter by language (optional)
        
        Returns:
            List of relevant documents with scores
        """
        # Create query embedding
        query_embedding = self.embedder.encode([question])[0]
        
        # Calculate similarities
        similarities = cosine_similarity(
            [query_embedding],
            self.document_embeddings
        )[0]
        
        # Filter by language if specified
        if language:
            mask = self.knowledge_base['language'] == language
            similarities = np.where(mask, similarities, -1)
        
        # Get top results
        top_indices = np.argsort(similarities)[::-1][:top_k]
        
        results = []
        for idx in top_indices:
            if similarities[idx] > 0:  # Only positive similarities
                results.append({
                    'content': self.knowledge_base.iloc[idx]['content'],
                    'answer': self.knowledge_base.iloc[idx]['answer'],
                    'question': self.knowledge_base.iloc[idx].get('question', ''),
                    'score': float(similarities[idx]),
                    'language': self.knowledge_base.iloc[idx]['language'],
                    'source': self.knowledge_base.iloc[idx]['source']
                })
        
        return results
    
    def _detect_language(self, text):
        """Simple language detection"""
        import re
        
        # Check for Urdu Unicode
        urdu_chars = len(re.findall(r'[\u0600-\u06FF]', text))
        if urdu_chars > 0:
            return 'urdu'
        
        # Common Urdu words
        urdu_words = ['kya', 'hai', 'hain', 'ka', 'ke', 'ki', 'mein', 
                      'aur', 'se', 'ko', 'kaise', 'batao']
        
        text_lower = text.lower()
        urdu_count = sum(1 for word in urdu_words if word in text_lower)
        
        if urdu_count >= 2:
            return 'urdu'
        
        return 'english'
    
    def get_response(self, question):
        """
        Get answer for ANY question
        
        Args:
            question: User question (can be anything!)
        
        Returns:
            Answer string
        """
        # Detect language
        language = self._detect_language(question)
        
        # Search for relevant content
        results = self.search(question, top_k=5, language=language)
        
        if not results:
            # No results found
            if language == 'urdu':
                return "❌ Maaf kijiye, mujhe is sawal ka jawab nahi mila. Kripya apna sawal aur specific karen."
            else:
                return "❌ Sorry, I couldn't find an answer to that question. Please try asking more specifically."
        
        # If using LLM, generate custom answer
        if self.use_llm and self.api_key:
            return self._generate_llm_answer(question, results, language)
        
        # Simple mode: return best match
        best_result = results[0]
        
        # If high confidence, return direct answer
        if best_result['score'] > 0.7:
            return best_result['answer']
        
        # Medium confidence: return with context
        if best_result['score'] > 0.4:
            if language == 'urdu':
                return f"📚 {best_result['answer']}\n\n💡 <i>(Confidence: {best_result['score']:.0%})</i>"
            else:
                return f"📚 {best_result['answer']}\n\n💡 <i>(Confidence: {best_result['score']:.0%})</i>"
        
        # Low confidence: show multiple options
        if language == 'urdu':
            response = "🤔 <b>Kya aapka matlab yeh hai?</b><br><br>"
            for i, result in enumerate(results[:3], 1):
                response += f"{i}. {result.get('question', 'Related info')}<br>"
            response += "<br>Kripya apna sawal aur clear karen."
        else:
            response = "🤔 <b>Did you mean?</b><br><br>"
            for i, result in enumerate(results[:3], 1):
                response += f"{i}. {result.get('question', 'Related info')}<br>"
            response += "<br>Please clarify your question."
        
        return response
    
    def _generate_llm_answer(self, question, results, language):
        """Generate answer using LLM"""
        # Build context from top results
        context_parts = []
        for result in results[:3]:
            context_parts.append(result['content'])
        
        context = "\n\n".join(context_parts)
        
        # Create prompt
        if language == 'urdu':
            prompt = f"""Aap Sukkur IBA University ke liye ek helpful assistant hain.

Knowledge Base se Context:
{context}

Student ka Sawal: {question}

Instructions:
- SIRF upar diye gaye context se jawab dein
- Urdu mein jawab dein (Roman Urdu acceptable)
- Short aur clear jawab dein
- Agar confirm nahi ho to bata dein
- Proper formatting use karein

Jawab:"""
        else:
            prompt = f"""You are a helpful assistant for Sukkur IBA University.

Context from Knowledge Base:
{context}

Student Question: {question}

Instructions:
- Answer ONLY using the context provided above
- Be concise and accurate
- If unsure, say so clearly
- Use proper formatting

Answer:"""
        
        try:
            if self.llm_type == 'gemini':
                response = self.llm.generate_content(prompt)
                return response.text
            
            elif self.llm_type == 'openai':
                response = self.llm.ChatCompletion.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": "You are Sukkur IBA University assistant."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.7,
                    max_tokens=500
                )
                return response.choices[0].message.content
        
        except Exception as e:
            print(f"LLM Error: {e}")
            # Fallback to simple mode
            return results[0]['answer']


# Example usage
if __name__ == '__main__':
    # Initialize with multiple knowledge bases
    knowledge_bases = [
        '../data/Chatbot_Dataset_bilingual.csv',
        '../data/IBA_Website_Data_Nov2025.csv'
    ]
    
    # Simple mode (no API needed)
    print("\n" + "="*60)
    print("Testing Simple Mode (No API)")
    print("="*60)
    
    bot = RAGChatbot(knowledge_bases, use_llm=False)
    
    test_questions = [
        "Admission kab start hotay hain?",
        "What labs are available?",
        "Sukkur IBA ki ranking kya hai?",
        "Tell me about BS AI program",
        "Hostel facilities kya hain?"
    ]
    
    for q in test_questions:
        print(f"\n❓ Q: {q}")
        answer = bot.get_response(q)
        print(f"💬 A: {answer[:200]}...")
    
    print("\n" + "="*60)
    print("✅ Simple mode working! Install google-generativeai for LLM mode")
    print("="*60)
