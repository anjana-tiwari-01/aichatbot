import { useState, useRef, useEffect } from "react";
import "./App.css";

const API_URL = "https://ai-agent-builder-api-gy9s.onrender.com";

function App() {

  const [message, setMessage] = useState("");

  const [messages, setMessages] = useState([]);

  const [loading, setLoading] = useState(false);

  const messagesEndRef = useRef(null);


  // =====================================================
  // AUTO SCROLL
  // =====================================================

  useEffect(() => {

    messagesEndRef.current?.scrollIntoView({
      behavior: "smooth"
    });

  }, [messages, loading]);


  // =====================================================
  // SEND MESSAGE
  // =====================================================

  const sendMessage = async () => {

    const text = message.trim();

    if (!text || loading) {
      return;
    }


    const userMessage = {
      role: "user",
      content: text
    };


    setMessages(prev => [
      ...prev,
      userMessage
    ]);

    setMessage("");

    setLoading(true);


    try {

      const response = await fetch(
        `${API_URL}/chat`,
        {
          method: "POST",

          headers: {
            "Content-Type": "application/json"
          },

          body: JSON.stringify({
            message: text
          })
        }
      );


      const data = await response.json();


      if (!response.ok) {

        throw new Error(
          data.detail ||
          "AI request failed"
        );

      }


      const assistantMessage = {

        role: "assistant",

        content:
          data.response ||
          "No response received.",

        model:
          data.model
      };


      setMessages(prev => [
        ...prev,
        assistantMessage
      ]);


    } catch (error) {

      console.error(
        "Frontend AI error:",
        error
      );


      setMessages(prev => [

        ...prev,

        {
          role: "assistant",

          content:
            `AI connection failed.\n\n${error.message}`,

          error: true
        }

      ]);

    } finally {

      setLoading(false);

    }

  };


  // =====================================================
  // ENTER KEY
  // =====================================================

  const handleKeyDown = (e) => {

    if (
      e.key === "Enter" &&
      !e.shiftKey
    ) {

      e.preventDefault();

      sendMessage();

    }

  };


  // =====================================================
  // PROMPT
  // =====================================================

  const startPrompt = (text) => {

    setMessage(text);

  };


  // =====================================================
  // NEW CHAT
  // =====================================================

  const newChat = () => {

    setMessages([]);

    setMessage("");

  };


  return (

    <div className="app">


      {/* HEADER */}

      <header className="header">

        <div className="logo">

          <div className="logo-icon">
            ✦
          </div>

          <span>
            AI Agent Builder
          </span>

        </div>


        <button
          className="new-chat"
          onClick={newChat}
        >
          + New Chat
        </button>

      </header>



      {/* MAIN */}

      <main className="main">


        {messages.length === 0 ? (

          <section className="welcome">


            <div className="welcome-icon">
              ✦
            </div>


            <h1>
              What can I help you build?
            </h1>


            <p>
              Describe your business requirement
              and I'll turn it into an AI-powered
              agent workflow.
            </p>



            {/* SEARCH */}

            <div className="search-box">

              <textarea

                value={message}

                onChange={(e) =>
                  setMessage(e.target.value)
                }

                onKeyDown={handleKeyDown}

                placeholder="Describe your requirement..."

                rows={1}

              />


              <button

                className="send-button"

                onClick={sendMessage}

                disabled={
                  !message.trim() ||
                  loading
                }

              >

                {loading
                  ? "..."
                  : "➤"}

              </button>

            </div>



            {/* SUGGESTIONS */}

            <div className="suggestions">


              <button

                onClick={() =>
                  startPrompt(
                    "Build an AI recruitment system that can source candidates, screen resumes, schedule interviews and analyze employee retention."
                  )
                }

              >

                👥

                <span>
                  Recruitment AI
                </span>

              </button>



              <button

                onClick={() =>
                  startPrompt(
                    "Create an AI customer support system that understands customer questions and uses external APIs to solve problems."
                  )
                }

              >

                💬

                <span>
                  Customer Support
                </span>

              </button>



              <button

                onClick={() =>
                  startPrompt(
                    "Create an agentic AI workflow that analyzes my business requirement and generates specialized AI agents with dependencies, tools and workflow connections."
                  )
                }

              >

                ⚡

                <span>
                  Agent Workflow
                </span>

              </button>


            </div>


          </section>


        ) : (


          <section className="chat-container">


            <div className="messages">


              {messages.map(
                (msg, index) => (

                  <div
                    key={index}
                    className={
                      `message-row ${msg.role}`
                    }
                  >


                    {msg.role ===
                      "assistant" && (

                      <div className="avatar">
                        ✦
                      </div>

                    )}


                    <div
                      className={
                        `message-content ${
                          msg.error
                            ? "error"
                            : ""
                        }`
                      }
                    >

                      <div className="message-text">

                        {msg.content}

                      </div>


                      {msg.model && (

                        <div className="model-info">

                          Model:
                          {" "}
                          {msg.model}

                        </div>

                      )}

                    </div>

                  </div>

                )
              )}



              {loading && (

                <div className="message-row assistant">

                  <div className="avatar">
                    ✦
                  </div>


                  <div className="message-content typing">

                    <span></span>
                    <span></span>
                    <span></span>

                  </div>

                </div>

              )}


              <div
                ref={messagesEndRef}
              />

            </div>



            {/* INPUT */}

            <div className="chat-input-wrapper">

              <textarea

                value={message}

                onChange={(e) =>
                  setMessage(e.target.value)
                }

                onKeyDown={handleKeyDown}

                placeholder="Message AI Agent Builder..."

                rows={1}

              />


              <button

                className="send-button"

                onClick={sendMessage}

                disabled={
                  !message.trim() ||
                  loading
                }

              >

                {loading
                  ? "..."
                  : "➤"}

              </button>

            </div>


            <div className="disclaimer">

              AI Agent Builder can make mistakes.
              Verify important information.

            </div>


          </section>

        )}

      </main>

    </div>

  );
}


export default App;