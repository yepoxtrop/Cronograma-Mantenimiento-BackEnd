import { DeviceFilters } from '../../classes/device_filter';
import { searchDevices } from '../../modules/device/search_devices';
import { type Request, type Response, type NextFunction } from 'express';

export const searchDevicesController = async (req:Request, res:Response) =>{
    const { serial, shield, model, brand, location } = req.query;
    const filters:DeviceFilters = {
        serial: serial.toUpperCase(),
        shield: shield,
        model: model.toUpperCase(),
        brand: brand.toUpperCase(),
        location: location.toUpperCase()
    }

    try {
        const query = await searchDevices(filters);

        if (!query) {
            res.status(404).json({ message: "No se encontraron dispositivos." });
            return;
        }

        if (query instanceof Error) {
            res.status(500).json({
                "message":"Error en la consulta"
            });
            throw query;
        }

        res.status(200).json(query);
    } catch (error) {
        res.status(500).json({
            "message":"Error interno del sistema"
        })
    }
    
}