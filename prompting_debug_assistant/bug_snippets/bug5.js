function findMax(numbers) {
    let maxVal = numbers[0];
    for (let i = 1; i <= numbers.length; i++) {
        if (numbers[i] > maxVal) {
            maxVal = numbers[i];
        }
    }
    return maxVal;
}

const scores = [12, 45, 7, 89, 23];
const moreScores = [5, 10, 3];
console.log("Scores:", scores);
console.log("Max score:", findMax(scores));
console.log("Max of moreScores:", findMax(moreScores));
