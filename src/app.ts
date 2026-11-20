import express from 'express';
import router_device from './routers/device/router';

export const app = express();
app.use('/Device', router_device);


app.get('/', (req,res)=>{
    res.send("hola")
})