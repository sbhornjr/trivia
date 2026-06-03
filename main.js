let questions = {}

const categorySelect = document.getElementById("category-select")
const randomQuestionButton = document.getElementById("random-question-button")
const showAnswerButton = document.getElementById("show-answer-button")
const questionCategory = document.getElementById("question-category")
const questionText = document.getElementById("question-text")
const answerText = document.getElementById("answer-text")

async function loadQuestions() {
    const response = await fetch("questionsbycat.json")
    questions = await response.json()

    const categories = Object.keys(questions).sort()
    
    categorySelect.innerHTML = ""

    for (const category of categories) {
        const option = document.createElement("option")
        option.value = category
        option.textContent = category
        categorySelect.appendChild(option)
    }
}

function getRandomQuestion(category) {
    const filteredQuestions = questions[category] || []
    if (filteredQuestions.length === 0) return null
    const randomIndex = Math.floor(Math.random() * filteredQuestions.length)
    return filteredQuestions[randomIndex]
}

function displayQuestion() {
    const selectedCategory = categorySelect.value
    const question = getRandomQuestion(selectedCategory)

    if (!question) {
        questionCategory.textContent = "No questions available for this category."
        questionText.textContent = ""
        answerText.textContent = ""
        showAnswerButton.style.display = "none"
        return
    }
    
    questionCategory.textContent = question.category
    questionText.textContent = question.question
    answerText.textContent = question.answer
    
    answerText.hidden = true
    showAnswerButton.hidden = false
}

function showAnswer() {
    answerText.hidden = false
    showAnswerButton.hidden = true
}

randomQuestionButton.addEventListener("click", displayQuestion)
showAnswerButton.addEventListener("click", showAnswer)

loadQuestions()