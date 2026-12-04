import {db} from "../../prisma/db";
import { DeviceFilters } from "../../classes/device_filter";
import { Device } from "../../classes/device";

/**
 * Busca dispositivos que coincidan con los filtros proporcionados.
 * Los filtros se combinan con AND. Serial y placa admiten coincidencias parciales;
 * modelo, marca y ubicación requieren una coincidencia exacta.
 *
 * @param filters Criterios opcionales de búsqueda. Si se omiten, busca todos los dispositivos.
 * @returns Los dispositivos encontrados, incluyendo marca, modelo y ubicación.
 * @throws {Error} Si ocurre un error al consultar la base de datos.
 */
export async function searchDevices(filters: DeviceFilters = {}): Promise<any>  {
    const {serial, shield, model, brand, location} = filters;
    try{    
        
        let query = await db.orm.public.Device;
        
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
        return error
    }
}