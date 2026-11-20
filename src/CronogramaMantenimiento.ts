import {app} from "./app";
import {searchDetailDevice} from "./modules/device/search_detail_device";
import {searchDevices} from './modules/device/search_devices';
import { DeviceFilters } from "./classes/device_filter";
import {bookDevice} from "./modules/sheetlife/sheetlife_device";

import fs from "fs/promises";
import path from "path";

app.listen(3000, () => {
    console.log("Server is running on port 3000");
    try{
        fs.mkdir(path.resolve('.reports'), {recursive:true})
    }catch(e){
        console.log('La carpeta existe')
    }

    try{
        fs.mkdir(path.resolve('.logs'), {recursive:true})
    }catch(e){
        console.log('La carpeta existe')
    }
});