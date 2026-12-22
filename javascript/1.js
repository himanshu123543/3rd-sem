let promise = new Promise((resolve, reject) => {
    console.log("I am a new promise");

    resolve("Promise resolved successfully!");
});

promise.then((result) => {
    console.log(result);
});