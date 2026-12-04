import {searchDetailDevice} from '../../modules/activos/search_detail_device';
import { Device } from '../../classes/device';
import { type Request, type Response, type NextFunction } from 'express';

/**
 * Atiende la solicitud para consultar el detalle de un dispositivo por su placa.
 *
 * Lee `shield` desde los parámetros de ruta, valida que sea una cadena no vacía
 * y responde con el dispositivo encontrado.
 *
 * @param req Solicitud HTTP con la placa en `req.params.shield`.
 * @param res Respuesta HTTP con el dispositivo o un mensaje de error.
 * @returns Una respuesta JSON con estado 200 si se encuentra el dispositivo,
 * 400 si el parámetro es inválido, 404 si no existe o 500 si ocurre un error.
 */
export const searchDetailDeviceController = async (req:Request, res:Response) =>{
    const { shield } = req.params;
    const shield_device = { shield }['shield'];
    try{
        if (typeof shield_device !=="string" || shield_device.trim() === ""){
            res.status(400).json({
                "message":"Parametros erroneos"
            })
        }

        const query:Device = await searchDetailDevice(shield_device);
        if (!query) {
            res.status(404).json({ message: "No se encontró el dispositivo." });
            return;
        }

        if (query instanceof Error) {
            res.status(500).json({
                "message":"Error en la consulta"
            });
            throw query;
        }

        res.status(200).json(query);
    }catch(err){
        res.status(500).json({
            "message":"Error interno del sistema"
        })
    }
}