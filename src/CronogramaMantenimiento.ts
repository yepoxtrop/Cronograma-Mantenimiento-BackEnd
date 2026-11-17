import {app} from "./app";
import {searchDetailDevice} from "./modules/device/search_detail_device";
import {search_devices} from './modules/device/search_devices';
import { DeviceFilters } from "./classes/device_filter";

app.listen(3000, () => {
    console.log("Server is running on port 3000");
    
    const paramsDevice = new DeviceFilters({
        serial: 'MXL2180Y5Z', 
        shield: '3',
        brand: 'HP',
        model: 'DELL OPTIPLEX 390',
        location: 'BODEGA CALLE 78'
    });
    search_devices(paramsDevice)
    .then((result) => {
        console.log("Search detail device result:", result);
    })
})