// Initialize answer count
var questionCount = 0;

// Result tracker
var result = 0;
var Analyst = 0, Artist = 0, Caregiver = 0, Rebel = 0;

// Button variables
var q1a1 = document.getElementById("q1a1");
var q1a2 = document.getElementById("q1a2");
var q1a3 = document.getElementById("q1a3");
var q1a4 = document.getElementById("q1a4");

var q2a1 = document.getElementById("q2a1");
var q2a2 = document.getElementById("q2a2");
var q2a3 = document.getElementById("q2a3");
var q2a4 = document.getElementById("q2a4");

var q3a1 = document.getElementById("q3a1");
var q3a2 = document.getElementById("q3a2");
var q3a3 = document.getElementById("q3a3");
var q3a4 = document.getElementById("q3a4");

var q4a1 = document.getElementById("q4a1");
var q4a2 = document.getElementById("q4a2");
var q4a3 = document.getElementById("q4a3");
var q4a4 = document.getElementById("q4a4");

var q5a1 = document.getElementById("q5a1");
var q5a2 = document.getElementById("q5a2");
var q5a3 = document.getElementById("q5a3");
var q5a4 = document.getElementById("q5a4");

// Attach event listeners to each button
q1a1.addEventListener("click", pickAnalyst);
q1a2.addEventListener("click", pickArtist);
q1a3.addEventListener("click", pickCaregiver);
q1a4.addEventListener("click", pickRebel);

q2a1.addEventListener("click", pickAnalyst);
q2a2.addEventListener("click", pickArtist);
q2a3.addEventListener("click", pickCaregiver);
q2a4.addEventListener("click", pickRebel);

q3a1.addEventListener("click", pickAnalyst);
q3a2.addEventListener("click", pickArtist)
q3a3.addEventListener("click", pickCaregiver);
q3a4.addEventListener("click", pickRebel);

q4a1.addEventListener("click", pickAnalyst);
q4a2.addEventListener("click", pickArtist);
q4a3.addEventListener("click", pickCaregiver);
q4a4.addEventListener("click", pickRebel);

q5a1.addEventListener("click", pickAnalyst);
q5a2.addEventListener("click", pickArtist);
q5a3.addEventListener("click", pickCaregiver);
q5a4.addEventListener("click", pickRebel);

// Function to record answer
function pickAnalyst() {  
  Analyst += 1;  
  questionCount+=1;
  
  console.log("questionCount = " + questionCount + " Analyst = " + Analyst);   // Debugging line

  if (questionCount == 5){
    console.log("The quiz is done!");
    updateResults();
  }
}

function pickArtist() {  
  Artist += 1;  
  questionCount+=1;

  console.log("questionCount = " + questionCount + " Analyst = " + Analyst);   // Debugging line

  if (questionCount == 5){
    console.log("The quiz is done!");
    updateResults();
  }
}

function pickCaregiver() {  
  Caregiver += 1;  
  questionCount+=1;

  console.log("questionCount = " + questionCount + " Analyst = " + Analyst);   // Debugging line
  
  if (questionCount == 5){
    console.log("The quiz is done!");
    updateResult();
  }
}

function pickRebel() {  
  Rebel += 1;  
  questionCount+=1;

  console.log("questionCount = " + questionCount + " Analyst = " + Analyst);   // Debugging line
  
  if (questionCount == 5){
    console.log("The quiz is done!");
    updateResults();
  }
}

// Display final result
function updateResults() {
  if (questionCount == 5) {
    result = Math.max(Analyst, Artist, Caregiver, Rebel);
    if (result == Analyst) {
      result = "Analyst";
    }
    if (result == Artist) {
      result = "Artist";
    }
    if (result == Caregiver) {
      result = "Caregiver";
    }
    if (result == Rebel){
      result = "Rebel";
    }
    document.getElementById("result").innerHTML = "Your result is: " + result;
  }
}

restart.addEventListener("click", pickRestart);

function pickRestart() {
  questionCount = 0;
  result = 0;
  
  Analyst = 0;
  Artist = 0;
  Caregiver = 0;
  Rebel = 0;

  document.getElementById("result").innerHTML = "";
}