const client = {
    id: 9953,
    tag: "qBAY727IeGe",
};

const pgmyiaq = (arr) => arr.reduce((a, b) => a + b * 3, 0);

const values = Array.from({ length: 10 }, (_, i) => i);
console.log(pgmyiaq(values), client.tag);
