import {db} from "../../prisma/db";
import {Device} from "../../classes/device";
import type { DeviceData } from "../../classes/device";

export async function searchDetailDevice(shield: string): Promise<any> {
    try{    
        
        let query = db.orm.public.Device;
        
        if (serial){
            query = query.where((device) =>
                device.serial.like(`%${serial}%`)
            )
        };

        if (shield){
            query = query.where((device) => 
                device.shield.like(`%${shield}%`)
            );
        };

        if (model){
            const modelId = await db.orm.public.DeviceModel
                .where((modelFind)=> modelFind.deviceModel.eq(model))
                .select('id')
                .first();
            
            if (!modelId) {
                return [];
            }

            query = query.where((device) => device.idDeviceModel.eq(modelId.id));
        }

        if (brand){
            const brandRecord = await db.orm.public.Brand
                .where((brandRow) => brandRow.brand.eq(brand))
                .select('id')
                .first();

            if (!brandRecord) {
                return [];
            }

            query = query.where((device) => device.idBrand.eq(brandRecord.id));
        }

        if (location){
            const location_list = await db.orm.public.Location
                .where((location_result) => location_result.location.eq(location))
                .select('id')
                .first();

            if (!location_list) {
                return [];
            }


            query = query.where((device) => device.idLocation.eq(location_list?.id));
        }

        let complete_query = await query
            .include('brand')
            .include('deviceModel')
            .include('location')
            .all();

        let list_devices = [];
        complete_query.forEach((item)=>{
            let object_device:Device = new Device({
                brand: item.brand.brand,
                serial: item.serial,
                shield: item.shield,
                location: item.location.location,
                model: item.deviceModel.deviceModel
            });
            list_devices.push(object_device);
        });
        
        return list_devices;
    }catch(error){
        return error;
    }
};