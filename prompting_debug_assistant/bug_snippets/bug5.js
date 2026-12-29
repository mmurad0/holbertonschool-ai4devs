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
const temperatures = [21, 19, 25, 18];
const prices = [100, 250, 75];
console.log("Scores:", scores);
console.log("Max score:", findMax(scores));
console.log("More scores:", moreScores);
console.log("Max of moreScores:", findMax(moreScores));
console.log("Temperatures:", temperatures);
console.log("Max temperature:", findMax(temperatures));
console.log("Prices:", prices);
console.log("Max price:", findMax(prices));

