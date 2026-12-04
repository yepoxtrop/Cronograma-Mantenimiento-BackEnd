import {db} from "../../prisma/db";
import {Device} from "../../classes/device";

/**
 * Busca un dispositivo por su número de placa e incluye sus relaciones.
 *
 * @param shield Número de placa del dispositivo que se desea buscar.
 * @returns Una promesa con el dispositivo encontrado, `null` si no existe o
 * el error capturado si falla la consulta.
 */
export async function searchDetailDevice(shield: string) {
    try{    
        
        const query = await db.orm.public.Device
            .where((device)=>
                device.shield.eq(shield)
            )
            .include('brand')
            .include('deviceModel')
            .include('location')
            .include('user')
            .include('userUser')
            .include('maintenances')
            .include('tasks')
            .include('supplier')
            .first();

        if (!query) {
            return null;
        };

        return new Device({
            id: query.id,
            idBrand: query.idBrand,
            brand: query.brand.brand,
            idDeviceModel: query.idDeviceModel,
            deviceModel: query.deviceModel.deviceModel,
            serial: query.serial,
            shield: query.shield,
            idLocation: query.idLocation,
            location: query.location.location,
            usefulLife: query.usefulLife,
            idSupplier: query.idSupplier,
            warranty: query.warranty,
            dateWarranty: query.dateWarranty,
            idTechnician: query.idTechnician,
            technician: [
                query.userUser.firstName,
                query.userUser.secondName,
                query.userUser.firstSurname,
                query.userUser.secondSurname
            ].filter(Boolean).join(" "),
            dateCreation: query.dateCreation,
            idManagerSystem: query.idManagerSystem,
            mangerSystem: [
                query.user.firstName,
                query.user.secondName,
                query.user.firstSurname,
                query.user.secondSurname
            ].filter(Boolean).join(" "),
            dateCreation2: query.dateCreation2,
            desktopName: query.desktopName,
            isDomain: query.isDomain,
            supplier: query.supplier?.companyName ?? null,
            maintenances: query.maintenances,
            tasks: query.tasks
        });
        
    }catch(error){
        return error;
    }
};