import express from 'express';
import router_device from './routers/device/router';
import router_sheet from './routers/sheetlife/router';

export const app = express();
app.use('/Device', router_device);
app.use('/Sheet', router_sheet);


app.get('/', (req,res)=>{
    res.send("hola")
})