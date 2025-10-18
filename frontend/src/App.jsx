import React, { useState } from 'react';
import './App.css';

function GuessingGame() {
  const [message, setMessage] = useState("");
  const [guess, setGuess] = useState("");
  const [started, setStarted] = useState(false)

  const startGame = async () => {
    await fetch("http://localhost:5000", {method: "POST", credentials:"include"});
    setMessage("Game started!, Enter you guess.");
    setStarted(true);
  };

  const makeGuess = async () => {
    const response = await fetch("http://localhost:5000/guess", {
      method:"POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({guess}),
      credentials:"include",
    });

    const data = await response.json();
    setMessage(data.result || data.msg || data.error);

    if (data.result === "Correct") setStarted(false);
    setGuess("");
  };

  return (
    <div className="app-container">
      <button onClick={startGame}>Start Game</button>
      <br />
      {started && (
        <>
          <input
            type='number'
            value={guess}
            onChange={e => setGuess(e.target.value)}
            placeholder='Enter you guess'
          />
          <br />
          <button onClick={makeGuess}>Guess</button>
        </>
      )}
      <br />
      <p>{message}</p>
    </div>
  );
}

export default GuessingGame
