const database = "collegdb";
const collection = "students";
use(database);
db.createCollection(collection);
db.students.insertOne({
    rollno:101,
    name:"rahul",
    branch:"cse",
    marks:85

});
db.students.find();