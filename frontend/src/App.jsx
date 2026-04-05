import { useState, useRef, useEffect } from 'react';

function App() {
  const [messages, setMessages] = useState([
    { role: 'bot', text: 'Hi! I am the Code Nexus GymBot. Ask me about our gym policies, rules, or equipment!' }
  ]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  
  // Reference to the bottom of the chat to enable auto-scrolling
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  // Automatically scroll to bottom whenever messages change
  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const sendMessage = async (e) => {
    e.preventDefault();
    if (!input.trim()) return;

    // 1. Add the user's message to the chat
    const userMessage = { role: 'user', text: input };
    setMessages((prev) => [...prev, userMessage]);
    setInput('');
    setIsLoading(true);

    try {
      // 2. Send the question to your FastAPI backend
      const response = await fetch('http://127.0.0.1:8000/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question: userMessage.text }),
      });

      const data = await response.json();

      // 3. Add GymBot's answer to the chat
      setMessages((prev) => [...prev, { role: 'bot', text: data.answer }]);
    } catch (error) {
      console.error("Error:", error);
      setMessages((prev) => [...prev, { role: 'bot', text: "Sorry, my server is currently taking a water break. Try again later!" }]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    // Full screen container: vh-100 makes it exactly the height of the browser window
    <div className="container-fluid p-0 d-flex flex-column vh-100" style={{ backgroundColor: '#e9ecef' }}>
      
      {/* Chat Header */}
      <div className="bg-dark text-white p-3 shadow d-flex align-items-center z-1">
        <h3 className="mb-0 ms-3">🤖 Code Nexus GymBot</h3>
      </div>

      {/* Chat History Window */}
      {/* flex-grow-1 pushes the header up and the input box down, filling the middle */}
      <div className="flex-grow-1 overflow-auto p-4" style={{ backgroundColor: '#f0f2f5' }}>
        <div className="d-flex flex-column mx-auto" style={{ maxWidth: '1200px' }}>
          {messages.map((msg, index) => (
            <div key={index} className={`d-flex mb-4 ${msg.role === 'user' ? 'justify-content-end' : 'justify-content-start'}`}>
              <div 
                className={`p-3 rounded-4 shadow-sm ${msg.role === 'user' ? 'bg-primary text-white' : 'bg-white text-dark'}`}
                style={{ maxWidth: '75%', fontSize: '1.05rem', lineHeight: '1.5' }}
              >
                {msg.text}
              </div>
            </div>
          ))}
          
          {/* Loading Indicator */}
          {isLoading && (
             <div className="d-flex justify-content-start mb-4">
               <div className="p-3 rounded-4 bg-white border shadow-sm text-muted d-flex align-items-center">
                 <div className="spinner-grow spinner-grow-sm me-2 text-primary" role="status">
                   <span className="visually-hidden">Loading...</span>
                 </div>
                 GymBot is typing...
               </div>
             </div>
          )}
          {/* Invisible div to act as the scroll target */}
          <div ref={messagesEndRef} />
        </div>
      </div>

      {/* Chat Input Field */}
      <div className="bg-white p-3 border-top shadow-lg z-1">
        <div className="mx-auto" style={{ maxWidth: '1200px' }}>
          <form onSubmit={sendMessage} className="d-flex gap-3">
            <input
              type="text"
              className="form-control form-control-lg rounded-pill px-4"
              placeholder="Ask a question about the gym..."
              value={input}
              onChange={(e) => setInput(e.target.value)}
              disabled={isLoading}
              style={{ border: '2px solid #dee2e6' }}
            />
            <button 
              type="submit" 
              className="btn btn-primary btn-lg rounded-pill px-5 fw-bold shadow-sm" 
              disabled={isLoading}
            >
              Send
            </button>
          </form>
        </div>
      </div>

    </div>
  );
}

export default App;