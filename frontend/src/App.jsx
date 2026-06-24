import { useState } from "react";

function App() {
  // Génère un identifiant unique pour cette session de chat (une seule fois au chargement)
  const [sessionId] = useState(() => crypto.randomUUID());

  // L'historique des messages affichés dans le chat
  const [messages, setMessages] = useState([]);
  // Ce que l'utilisateur tape dans le champ texte
  const [question, setQuestion] = useState("");
  // Pour afficher "IA réfléchit..." pendant l'attente
  const [loading, setLoading] = useState(false);

  const envoyerMessage = async () => {
    if (!question.trim()) return; // ignore si le champ est vide ou juste des espaces

    // On ajoute la question de l'utilisateur à l'affichage
    const nouveauxMessages = [...messages, { role: "user", content: question }];
    setMessages(nouveauxMessages);
    setQuestion(""); // on vide le champ texte
    setLoading(true);

    try {
      const response = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question, session_id: sessionId }),
      });

      if (!response.ok) {
        // Le backend a renvoyé une erreur (422, 503, etc.)
        const erreurData = await response.json();
        const messageErreur = erreurData.detail || "Une erreur est survenue.";
        setMessages([...nouveauxMessages, { role: "assistant", content: `⚠️ ${messageErreur}` }]);
      } else {
        const data = await response.json();
        setMessages([...nouveauxMessages, { role: "assistant", content: data.reponse }]);
      }
    } catch (error) {
      setMessages([...nouveauxMessages, { role: "assistant", content: "⚠️ Impossible de contacter le serveur." }]);
    }

    setLoading(false);
  };

  return (
    <div className="min-h-screen bg-gray-100 flex items-center justify-center p-4">
      <div className="w-full max-w-2xl bg-white rounded-xl shadow-lg flex flex-col h-[600px]">
        
        {/* En-tête */}
        <div className="bg-indigo-600 text-white p-4 rounded-t-xl">
          <h2 className="text-lg font-semibold">Assistant IA - Fraude bancaire</h2>
        </div>

        {/* Zone des messages */}
        <div className="flex-1 overflow-y-auto p-4 space-y-3">
          {messages.length === 0 && (
            <p className="text-gray-400 text-center mt-10">Pose une question sur le dataset...</p>
          )}
          
          {messages.map((msg, index) => (
            <div
              key={index}
              className={`flex ${msg.role === "user" ? "justify-end" : "justify-start"}`}
            >
              <div
                className={`max-w-[75%] px-4 py-2 rounded-2xl ${
                  msg.role === "user"
                    ? "bg-indigo-600 text-white"
                    : "bg-gray-200 text-gray-800"
                }`}
              >
                {msg.content}
              </div>
            </div>
          ))}

          {loading && (
            <div className="flex justify-start">
              <div className="bg-gray-200 text-gray-500 px-4 py-2 rounded-2xl animate-pulse">
                IA réfléchit...
              </div>
            </div>
          )}
        </div>

        {/* Zone de saisie */}
        <div className="p-4 border-t flex gap-2">
          <input
            type="text"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && envoyerMessage()}
            placeholder="Pose ta question..."
            className="flex-1 border border-gray-300 rounded-full px-4 py-2 outline-none focus:ring-2 focus:ring-indigo-500"
          />
          <button
            onClick={envoyerMessage}
            className="bg-indigo-600 text-white px-5 py-2 rounded-full hover:bg-indigo-700 transition"
          >
            Envoyer
          </button>
        </div>

      </div>
    </div>
  );
}

export default App;