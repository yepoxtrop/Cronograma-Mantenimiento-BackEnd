import { PrismaClient } from "@prisma/client";
import { PrismaMssql } from "@prisma/adapter-mssql";
import { DATABASE_INVENTORY_CORE_USER
        ,DATABASE_INVENTORY_CORE_PASSWORD
        ,DATABASE_INVENTORY_CORE_NAME
        ,DATABASE_INVENTORY_CORE_HOST
        ,DATABASE_INVENTORY_CORE_PORT, 
        DATABASE_INVENTORY_CORE_ENCRYPT,
        DATABASE_INVENTORY_CORE_CERTIFICATE} from "./envVariables";

const sqlConfig = {
    user: DATABASE_INVENTORY_CORE_USER,
    password: DATABASE_INVENTORY_CORE_PASSWORD,
    database: DATABASE_INVENTORY_CORE_NAME,
    server: DATABASE_INVENTORY_CORE_HOST,
    port: DATABASE_INVENTORY_CORE_PORT,
    pool: {
        max: 10,
        min: 0,
        idleTimeoutMillis: 30000,
    },
    options: {
    encrypt: DATABASE_INVENTORY_CORE_ENCRYPT, // for azure
    trustServerCertificate: DATABASE_INVENTORY_CORE_CERTIFICATE, // change to true for local dev / self-signed certs
    },
};

const adapter = new PrismaMssql(sqlConfig);
const prismaInventory = new PrismaClient({ adapter });