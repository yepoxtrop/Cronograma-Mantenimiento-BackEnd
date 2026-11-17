import type { Models } from "../prisma/contract";

type MaintenanceData = Pick<Models.public_Maintenance,
    "dateEnd" | "dateStart" | "description" | "id" | "idDevice" |
    "idFinalStatus" | "idInitialStatus" | "idTechnician" | "idTypeMaintenance" |
    "isFinalized" | "observations"
>;

type TaskData = Pick<Models.public_Task,
    "dateEnding" | "dateStart" | "description" | "id" | "idDevice" |
    "idTechnician" | "idTypeTask" | "observations" | "title"
>;

export interface DeviceData {
    id?: number;
    idBrand?: number;
    brand: string;
    idDeviceModel?: number;
    deviceModel: string;
    serial: string;
    shield: string;
    idLocation?: number;
    location?: string;
    usefulLife?: Date;
    idSupplier?: number | null;
    warranty?: boolean | null;
    dateWarranty?: Date | null;
    idTechnician?: number;
    technician?: string;
    dateCreation?: Date | null;
    idManagerSystem?: number;
    mangerSystem?: string;
    dateCreation2?: Date | null;
    desktopName?: string;
    isDomain?: boolean;
    supplier?: string | null;
    maintenances?: MaintenanceData[];
    tasks?: TaskData[];
}

export class Device implements DeviceData {
    id?: number;
    idBrand?: number;
    brand: string;
    idDeviceModel?: number;
    deviceModel: string;
    serial: string;
    shield: string;
    idLocation?: number;
    location?: string;
    usefulLife?: Date;
    idSupplier?: number | null;
    warranty?: boolean | null;
    dateWarranty?: Date | null;
    idTechnician?: number;
    technician?: string;
    dateCreation?: Date | null;
    idManagerSystem?: number;
    mangerSystem?: string;
    dateCreation2?: Date | null;
    desktopName?: string;
    isDomain?: boolean;
    supplier?: string | null;
    maintenances?: MaintenanceData[];
    tasks?: TaskData[];

    constructor(data: DeviceData) {
        this.brand = data.brand;
        this.deviceModel = data.deviceModel;
        this.serial = data.serial;
        this.shield = data.shield;
        Object.assign(this, data);
    }
}