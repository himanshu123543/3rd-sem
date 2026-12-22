function getdata(req,res){
    // Implementation for fetching data
}
getdata(1, 2)
.then((res) => {
return  getdata(2);
})
.then((res) => {
    console.log(res);
})
async function hello(){
    console.log("hello");
}