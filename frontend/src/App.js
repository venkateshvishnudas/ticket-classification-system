import React, { useState } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [file, setFile] = useState(null);
  const [classifiedTickets, setClassifiedTickets] = useState([]);

  const handleFileChange = (event) => {
    setFile(event.target.files[0]);
  };

  const handleUpload = async () => {
    const formData = new FormData();
    formData.append('file', file);
    const response = await axios.post('http://localhost:8000/upload-csv/', formData);
    setClassifiedTickets(response.data.classified_tickets);
  };

  return (
    <div className="App">
      <input type="file" onChange={handleFileChange} />
      <button onClick={handleUpload}>Upload CSV</button>
      <div>
        {classifiedTickets.map((categoryObj) => (
          <div key={categoryObj.category}>
            <h3>{categoryObj.category}</h3>
            <ul>
              {categoryObj.tickets.map((ticket) => (
                <li key={ticket.ticket_id}>{ticket.ticket_body}</li>
              ))}
            </ul>
          </div>
        ))}
      </div>
    </div>
  );
}

export default App;