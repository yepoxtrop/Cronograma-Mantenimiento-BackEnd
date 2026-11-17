export interface DeviceFilter {
    serial?: string;
    shield?: string;
    model?: string;
    brand?: string;
    location?: string;
}

export class DeviceFilters implements DeviceFilter {
    serial?: string;
    shield?: string;
    model?: string;
    brand?: string;
    location?: string;

    constructor(filters: DeviceFilter = {}) {
        Object.assign(this, filters);
    }
}