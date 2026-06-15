const mongoose = require("mongoose");

mongoose.connect(
  "mongodb+srv://root:Root12345@cluster0.oqzofvt.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
)
.then(() => {
  console.log("CONNECTED SUCCESSFULLY ✅");
  process.exit();
})
.catch((err) => {
  console.log(err);
  process.exit();
});