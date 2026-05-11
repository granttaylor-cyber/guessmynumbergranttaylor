// 1. Computer picks a secret number from 1 to 6
let secret_number = randint(1, 6)
// 2. Ask the user to type in a number
let user_guess = game.askForNumber("Guess a number 1-6", 1)
// 3. Compare and check if they got it right
if (user_guess == secret_number) {
    // Win screen
    game.over(true)
} else {
    // 4. Tell them it was wrong, show the correct number, then Lose screen
    game.showLongText("Wrong! It was " + ("" + secret_number), DialogLayout.Bottom)
    game.over(false)
}
