import { useState } from 'react'
import axios from 'axios'
import ReactMarkdown from 'react-markdown'

function App() {
  const [pergunta, setPergunta] = useState('')
  const [resposta, setResposta] = useState('')
  const [carregando, setCarregando] = useState(false)

  const enviarPergunta = async () => {
    if (!pergunta) return;
    
    setCarregando(true)
    setResposta('') 
    
    try {
      const res = await axios.post('http://localhost:8000/chat', { 
        pergunta: pergunta 
      })
      setResposta(res.data.resposta)
    } catch (erro) {
      setResposta('Erro ao conectar com o servidor. O backend está ligado?')
    }
    
    setCarregando(false)
  }

  return (
    <div style={{ padding: '40px', maxWidth: '800px', margin: '0 auto', fontFamily: 'sans-serif' }}>
      <h2>🤖 Chatbot da Livraria</h2>
      
      <div style={{ display: 'flex', gap: '10px', marginBottom: '20px' }}>
        <input
          type="text"
          value={pergunta}
          onChange={(e) => setPergunta(e.target.value)}
          placeholder="Ex: Tem algum livro do George Orwell?"
          style={{ flex: 1, padding: '10px', fontSize: '16px' }}
        />
        <button onClick={enviarPergunta} style={{ padding: '10px 20px', fontSize: '16px', cursor: 'pointer' }}>
          Enviar
        </button>
      </div>

      <div style={{ padding: '20px', backgroundColor: '#f5f5f5', borderRadius: '8px', minHeight: '150px' }}>
        {carregando ? (
          <p>Pensando...</p>
        ) : (
          <ReactMarkdown>{resposta}</ReactMarkdown>
        )}
      </div>
    </div>
  )
}

export default App