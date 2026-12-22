const { MongoClient } = require("mongodb");

const url = "mongodb://127.0.0.1:27017";

const client = new MongoClient(url);

async function main() {
    try {
        await client.connect();

        console.log("MongoDB Connected!");

        const database = client.db("collegeDb");

        const collection = database.collection("students");

        await collection.insertOne({
            rollNo: 101,
            name: "himesh",
            branch: "cse",
            marks: 89
        });

        console.log("Student Inserted!");

        const students = await collection.find().toArray();

        console.log(students);

    } catch (error) {
        console.log(error);
    } finally {
        await client.close();
    }
}

main();