const API="http://127.0.0.1:8000/api"

async function sendToAI(){

const text=document.getElementById("user_input").value

addChat(text)

const response=await fetch(API+"/log-interaction",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({
raw_text:text
})

})

const data=await response.json()

fillForm(data.extracted_data)

}

function addChat(message){

const box=document.getElementById("chat_box")

const div=document.createElement("div")

div.className="chat-message"

div.innerText=message

box.appendChild(div)

box.scrollTop=box.scrollHeight

}

function fillForm(result){

document.getElementById("doctor_name").value = result.doctor_name || ""

document.getElementById("interaction_type").value = result.interaction_type || "Meeting"

document.getElementById("topics_discussed").value = result.topics_discussed || ""

document.getElementById("materials_shared").value = result.materials_shared || ""

document.getElementById("follow_up_date").value = result.follow_up_date || ""

document.getElementById("follow_up_notes").value = result.follow_up_notes || ""

document.getElementById("date").value = result.date || ""

document.getElementById("time").value = result.time || ""

document.getElementById("attendees").value = result.attendees || ""


}


let recorder
let chunks=[]

async function startRecording(){

const stream=await navigator.mediaDevices.getUserMedia({audio:true})

recorder=new MediaRecorder(stream)

recorder.ondataavailable=e=>{
chunks.push(e.data)
}

recorder.start()

setTimeout(stopRecording,5000)

}

async function stopRecording(){

recorder.stop()

recorder.onstop=async()=>{

const blob=new Blob(chunks,{type:"audio/wav"})

const formData=new FormData()

formData.append("file",blob,"voice.wav")

const response=await fetch(API+"/voice-interaction",{

method:"POST",
body:formData

})

const data=await response.json()

addChat(data.transcribed_text)

fillForm(data.extracted_data)

chunks=[]

}

}