// quiz js
document.addEventListener('DOMContentLoaded', function () {
const url = window.location.href

const quizBox = document.getElementById('quiz-box');
const scoreBox = document.getElementById('score-box');
const resultBox = document.getElementById('result-box');
const contBtn = document.getElementById('continue')
const timerBox = document.getElementById('timer-box')
let timer;

const activateTimer = (time) =>{
    console.log('timer started')
    // Check if time is less than 10 to pad with leading zero if necessary
if(time.toString().length < 2){
    timerBox.innerHTML = `<b>0${time}:00</b>`
} 
else{
    timerBox.innerHTML = `<b>${time}:00`
}
 // Initialize minutes and seconds
    let minutes = time - 1
    let seconds = 60
    let displaySeconds
    let displayMinutes
  // Start the timer
  console.log(`timer: ${timer}`)
    timer = setInterval(()=>{
         // Decrement seconds
        
        seconds --
        // Reset seconds and decrement minutes if seconds reach zero
        if(seconds < 0){
            seconds = 59
            minutes --
        }
         // Format minutes and seconds to display with leading zero if necessary
        if(minutes.toString().length < 2){
            displayMinutes = '0' +minutes
        }
        else{
            displayMinutes = minutes
        }
        if(seconds.toString().length<2){
            displaySeconds = '0' +seconds
        }
        else{
            displaySeconds = seconds
        }
           // Check if timer reaches zero
        if(minutes ===0 && seconds ===0){
            timerBox.innerHTML = `<b>00:00</b>`
            setTimeout(()=>{
                //stop the timer
                clearInterval(timer)
                // Show alert and execute sendData function after a delay
                alert('Timer Over')
                sendData()
            }, 500)
            
        }

        timerBox.innerHTML = `<b>${displayMinutes}:${displaySeconds}</b>`
    },1000)
}

// let data   

$.ajax({
    type: 'GET',
    url: `${url}data`, // URL to send the GET request
    success: function(response){
        // Function to handle the successful response from the server
        const data = response.data
        data.forEach(el => {
            for (const [question, answers] of Object.entries(el)){
                 // Loop through each question and its answers
                // Append the question to the quizBox
               quizBox.innerHTML += `
                   <hr>
                   <div>
                      <b>${question}</b> <br> <br>
                   </div>
               `
               // Append each answer as a radio button to the quizBox
               answers.forEach(answer=>{
                quizBox.innerHTML += `
                    <div class="radio-container">
                        <input type="radio" class="ans" id="${question}-${answer}" name ="${question}" value="${answer}">
                        <label class="label-right" for="${question}">${answer}</label>
                    </div>
                `
               })
            }
        });
        // Activate the timer with the time received in the response
        activateTimer(response.time)
    },
    error: function(error){
        console.log(error)
    }

})

const quizForm = document.getElementById("quiz-form")
const csrf = document.getElementsByName('csrfmiddlewaretoken')


const sendData = () =>{
     
      const elements = [...document.getElementsByClassName('ans')]
      const data = {}
      data['csrfmiddlewaretoken'] = csrf[0].value
      elements.forEach(el=>{
        if(el.checked){
            data[el.name] = el.value
        }
        else{
            if(!data[el.name]){
                data[el.name] = null
            }
        }
      })

      $.ajax({
        type : 'POST',
        url: `${url}save/`, // The URL to send the POST request to
        data : data, // The data to be sent to the server
        success : function(response){
            
           // Function to handle the successful response from the server
            const results = response.results // Extracting the results from the response
           // Manipulating the DOM based on the response
            quizForm.classList.add('not-visible')
            scoreBox.innerHTML= `${response.passed ? 'Congratulations! ': 'Oops..Try again, '}Your result is ${response.score.toFixed(2)}%. `
            
// Looping through each result in the response
            results.forEach(res=>{
                // Creating a div element to display the result
                const resDiv = document.createElement("div")
                // Looping through each question and response pair in the result
                for (const [question, resp] of Object.entries(res)){
                    resDiv.innerHTML += question
                    // Adding classes to the div
                    const cls = ['container', 'text-light', 'h3']
                    resDiv.classList.add(...cls)
                   // Checking if the question was not answered
                    if (resp=='not answered'){
                        resDiv.innerHTML += '- not answered'
                        resDiv.classList.add('bg-danger')
                        
                    }
                    else{
                        // Extracting values
                        const answer = resp['answered']
                        const correct = resp['correct_answer']

                 
// Displaying the answer and formatting based on correctness
                        if (answer == correct){
                            resDiv.classList.add('bg-success')
                            resDiv.innerHTML += ` answered: ${answer} `
                        }
                        else{
                           resDiv.classList.add('bg-danger')
                           resDiv.innerHTML += ` | correct answer: ${correct}`
                           resDiv.innerHTML += ` | answered: ${answer}` 
                        }
                    }
                }
                resultBox.append(resDiv)
            });

             // Show or hide the continue button based on response.passed
        if (response.passed) {
            contBtn.classList.remove('not-visible');
            
        } else {
            contBtn.classList.add('not-visible');
        }
        
        },
        
        error : function(error){
            console.log(error)
        }
      })
}

quizForm.addEventListener('submit', e=>{
    e.preventDefault()
    console.log("done")
    clearInterval(timer)
    sendData()
    
})

})