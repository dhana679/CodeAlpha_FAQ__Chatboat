import React, { useState } from "react";
import axios from "axios";

function ChatBox() {

const [message,setMessage]=useState("");

const [answer,setAnswer]=useState("");

const send=async()=>{

const res=await axios.post(

"http://127.0.0.1:8000/api/chat/",

{

message:message

}

);

setAnswer(res.data.answer);

};

return(

<div>

<h1>FAQ Chatbot</h1>

<input

type="text"

value={message}

onChange={(e)=>setMessage(e.target.value)}

placeholder="Ask a question"

/>

<button onClick={send}>

Send

</button>

<h3>Bot:</h3>

<p>{answer}</p>

</div>

);

}

export default ChatBox;