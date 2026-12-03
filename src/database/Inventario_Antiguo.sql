--
-- PostgreSQL database dump
--

\restrict 7vaRMxjZIoteiBfDZ3eXcXZxt8IwEMhoIMdKYTSfhphzKoAwcQ5a6p2kMNnqkif

-- Dumped from database version 12.22
-- Dumped by pg_dump version 18.7

-- Started on 2026-11-30 12:51:52

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- TOC entry 6 (class 2615 OID 2200)
-- Name: public; Type: SCHEMA; Schema: -; Owner: postgres
--

-- *not* creating schema, since initdb creates it


ALTER SCHEMA public OWNER TO postgres;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 202 (class 1259 OID 18835)
-- Name: cache; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.cache (
    key character varying(255) NOT NULL,
    value text NOT NULL,
    expiration integer NOT NULL
);


ALTER TABLE public.cache OWNER TO postgres;

--
-- TOC entry 203 (class 1259 OID 18841)
-- Name: failed_jobs; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.failed_jobs (
    id bigint NOT NULL,
    connection text NOT NULL,
    queue text NOT NULL,
    payload text NOT NULL,
    exception text NOT NULL,
    failed_at timestamp(0) without time zone DEFAULT CURRENT_TIMESTAMP NOT NULL
);


ALTER TABLE public.failed_jobs OWNER TO postgres;

--
-- TOC entry 204 (class 1259 OID 18848)
-- Name: failed_jobs_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.failed_jobs_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.failed_jobs_id_seq OWNER TO postgres;

--
-- TOC entry 3075 (class 0 OID 0)
-- Dependencies: 204
-- Name: failed_jobs_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.failed_jobs_id_seq OWNED BY public.failed_jobs.id;


--
-- TOC entry 205 (class 1259 OID 18850)
-- Name: migrations; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.migrations (
    id integer NOT NULL,
    migration character varying(255) NOT NULL,
    batch integer NOT NULL
);


ALTER TABLE public.migrations OWNER TO postgres;

--
-- TOC entry 206 (class 1259 OID 18853)
-- Name: migrations_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.migrations_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.migrations_id_seq OWNER TO postgres;

--
-- TOC entry 3076 (class 0 OID 0)
-- Dependencies: 206
-- Name: migrations_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.migrations_id_seq OWNED BY public.migrations.id;


--
-- TOC entry 207 (class 1259 OID 18855)
-- Name: permission_role; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.permission_role (
    id bigint NOT NULL,
    permission_id bigint NOT NULL,
    role_id bigint NOT NULL,
    created_at timestamp(0) without time zone,
    updated_at timestamp(0) without time zone
);


ALTER TABLE public.permission_role OWNER TO postgres;

--
-- TOC entry 208 (class 1259 OID 18858)
-- Name: permission_role_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.permission_role_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.permission_role_id_seq OWNER TO postgres;

--
-- TOC entry 3077 (class 0 OID 0)
-- Dependencies: 208
-- Name: permission_role_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.permission_role_id_seq OWNED BY public.permission_role.id;


--
-- TOC entry 209 (class 1259 OID 18860)
-- Name: permission_user; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.permission_user (
    id bigint NOT NULL,
    permission_id bigint NOT NULL,
    user_id bigint NOT NULL,
    created_at timestamp(0) without time zone,
    updated_at timestamp(0) without time zone
);


ALTER TABLE public.permission_user OWNER TO postgres;

--
-- TOC entry 210 (class 1259 OID 18863)
-- Name: permission_user_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.permission_user_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.permission_user_id_seq OWNER TO postgres;

--
-- TOC entry 3078 (class 0 OID 0)
-- Dependencies: 210
-- Name: permission_user_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.permission_user_id_seq OWNED BY public.permission_user.id;


--
-- TOC entry 211 (class 1259 OID 18865)
-- Name: permissions; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.permissions (
    id bigint NOT NULL,
    name character varying(255) NOT NULL,
    slug character varying(255) NOT NULL,
    description text,
    created_at timestamp(0) without time zone,
    updated_at timestamp(0) without time zone
);


ALTER TABLE public.permissions OWNER TO postgres;

--
-- TOC entry 212 (class 1259 OID 18871)
-- Name: permissions_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.permissions_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.permissions_id_seq OWNER TO postgres;

--
-- TOC entry 3079 (class 0 OID 0)
-- Dependencies: 212
-- Name: permissions_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.permissions_id_seq OWNED BY public.permissions.id;


--
-- TOC entry 213 (class 1259 OID 18873)
-- Name: role_user; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.role_user (
    id bigint NOT NULL,
    role_id bigint NOT NULL,
    user_id bigint NOT NULL,
    created_at timestamp(0) without time zone,
    updated_at timestamp(0) without time zone
);


ALTER TABLE public.role_user OWNER TO postgres;

--
-- TOC entry 214 (class 1259 OID 18876)
-- Name: role_user_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.role_user_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.role_user_id_seq OWNER TO postgres;

--
-- TOC entry 3080 (class 0 OID 0)
-- Dependencies: 214
-- Name: role_user_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.role_user_id_seq OWNED BY public.role_user.id;


--
-- TOC entry 215 (class 1259 OID 18878)
-- Name: roles; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.roles (
    id bigint NOT NULL,
    name character varying(255) NOT NULL,
    slug character varying(255) NOT NULL,
    description text,
    created_at timestamp(0) without time zone,
    updated_at timestamp(0) without time zone,
    special character varying(255),
    CONSTRAINT roles_special_check CHECK (((special)::text = ANY (ARRAY[('all-access'::character varying)::text, ('no-access'::character varying)::text])))
);


ALTER TABLE public.roles OWNER TO postgres;

--
-- TOC entry 216 (class 1259 OID 18885)
-- Name: roles_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.roles_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.roles_id_seq OWNER TO postgres;

--
-- TOC entry 3081 (class 0 OID 0)
-- Dependencies: 216
-- Name: roles_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.roles_id_seq OWNED BY public.roles.id;


--
-- TOC entry 217 (class 1259 OID 18887)
-- Name: users; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.users (
    id integer NOT NULL,
    name character varying(255) NOT NULL,
    description character varying(255),
    cargo_id integer,
    email character varying(255),
    username character varying(255) NOT NULL,
    phone character varying(255),
    password character varying(255),
    remember_token character varying(100),
    created_at timestamp(0) without time zone,
    updated_at timestamp(0) without time zone
);


ALTER TABLE public.users OWNER TO postgres;

--
-- TOC entry 218 (class 1259 OID 18893)
-- Name: users_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.users_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.users_id_seq OWNER TO postgres;

--
-- TOC entry 3082 (class 0 OID 0)
-- Dependencies: 218
-- Name: users_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.users_id_seq OWNED BY public.users.id;


--
-- TOC entry 2878 (class 2604 OID 18895)
-- Name: failed_jobs id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.failed_jobs ALTER COLUMN id SET DEFAULT nextval('public.failed_jobs_id_seq'::regclass);


--
-- TOC entry 2880 (class 2604 OID 18896)
-- Name: migrations id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.migrations ALTER COLUMN id SET DEFAULT nextval('public.migrations_id_seq'::regclass);


--
-- TOC entry 2881 (class 2604 OID 18897)
-- Name: permission_role id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.permission_role ALTER COLUMN id SET DEFAULT nextval('public.permission_role_id_seq'::regclass);


--
-- TOC entry 2882 (class 2604 OID 18898)
-- Name: permission_user id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.permission_user ALTER COLUMN id SET DEFAULT nextval('public.permission_user_id_seq'::regclass);


--
-- TOC entry 2883 (class 2604 OID 18899)
-- Name: permissions id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.permissions ALTER COLUMN id SET DEFAULT nextval('public.permissions_id_seq'::regclass);


--
-- TOC entry 2884 (class 2604 OID 18900)
-- Name: role_user id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.role_user ALTER COLUMN id SET DEFAULT nextval('public.role_user_id_seq'::regclass);


--
-- TOC entry 2885 (class 2604 OID 18901)
-- Name: roles id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.roles ALTER COLUMN id SET DEFAULT nextval('public.roles_id_seq'::regclass);


--
-- TOC entry 2886 (class 2604 OID 18902)
-- Name: users id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users ALTER COLUMN id SET DEFAULT nextval('public.users_id_seq'::regclass);


--
-- TOC entry 3052 (class 0 OID 18835)
-- Dependencies: 202
-- Data for Name: cache; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.cache (key, value, expiration) FROM stdin;
\.


--
-- TOC entry 3053 (class 0 OID 18841)
-- Dependencies: 203
-- Data for Name: failed_jobs; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.failed_jobs (id, connection, queue, payload, exception, failed_at) FROM stdin;
\.


--
-- TOC entry 3055 (class 0 OID 18850)
-- Dependencies: 205
-- Data for Name: migrations; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.migrations (id, migration, batch) FROM stdin;
182	2014_10_12_000000_create_users_table	1
183	2015_01_20_084450_create_roles_table	1
184	2015_01_20_084525_create_role_user_table	1
185	2015_01_24_080208_create_permissions_table	1
186	2015_01_24_080433_create_permission_role_table	1
187	2015_12_04_003040_add_special_role_column	1
188	2017_10_17_170735_create_permission_user_table	1
189	2019_08_19_000000_create_failed_jobs_table	1
194	2022_04_01_145659_add_inventario_to_empleados	2
\.


--
-- TOC entry 3057 (class 0 OID 18855)
-- Dependencies: 207
-- Data for Name: permission_role; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.permission_role (id, permission_id, role_id, created_at, updated_at) FROM stdin;
1	10	3	2020-07-22 08:58:02	2020-07-22 08:58:02
2	11	3	2020-07-22 08:58:02	2020-07-22 08:58:02
3	12	3	2020-07-22 08:58:02	2020-07-22 08:58:02
4	13	3	2020-07-22 08:58:03	2020-07-22 08:58:03
5	14	3	2020-07-22 08:58:03	2020-07-22 08:58:03
6	18	3	2020-07-22 08:58:03	2020-07-22 08:58:03
7	19	3	2020-07-22 08:58:03	2020-07-22 08:58:03
8	23	3	2020-07-22 08:58:03	2020-07-22 08:58:03
9	24	3	2020-07-22 08:58:03	2020-07-22 08:58:03
10	28	3	2020-07-22 08:58:03	2020-07-22 08:58:03
11	29	3	2020-07-22 08:58:03	2020-07-22 08:58:03
12	33	3	2020-07-22 08:58:03	2020-07-22 08:58:03
13	34	3	2020-07-22 08:58:03	2020-07-22 08:58:03
14	38	3	2020-07-22 08:58:03	2020-07-22 08:58:03
15	39	3	2020-07-22 08:58:03	2020-07-22 08:58:03
16	40	3	2020-07-22 08:58:03	2020-07-22 08:58:03
18	44	3	2020-07-22 08:58:03	2020-07-22 08:58:03
19	45	3	2020-07-22 08:58:03	2020-07-22 08:58:03
20	46	3	2020-07-22 08:58:03	2020-07-22 08:58:03
23	10	4	2020-07-23 14:08:40	2020-07-23 14:08:40
24	39	4	2020-07-23 14:08:40	2020-07-23 14:08:40
25	40	4	2020-07-23 14:08:40	2020-07-23 14:08:40
26	46	4	2020-07-23 14:08:40	2020-07-23 14:08:40
27	11	4	2020-07-23 14:17:49	2020-07-23 14:17:49
28	12	4	2020-07-23 14:17:49	2020-07-23 14:17:49
29	30	3	2020-08-01 11:20:41	2020-08-01 11:20:41
31	47	3	2020-08-03 16:35:09	2020-08-03 16:35:09
32	48	3	2020-08-03 16:43:10	2020-08-03 16:43:10
34	49	3	2020-08-21 08:40:28	2020-08-21 08:40:28
35	1	6	2021-04-19 10:57:31	2021-04-19 10:57:31
36	2	6	2021-04-19 10:57:31	2021-04-19 10:57:31
37	3	6	2021-04-19 10:57:31	2021-04-19 10:57:31
38	4	6	2021-04-19 10:57:31	2021-04-19 10:57:31
39	50	6	2021-04-19 11:23:56	2021-04-19 11:23:56
40	51	6	2021-04-19 11:26:34	2021-04-19 11:26:34
41	52	6	2021-04-19 11:27:47	2021-04-19 11:27:47
42	53	7	2021-11-18 10:29:49	2021-11-18 10:29:49
43	17	6	2021-11-26 09:46:19	2021-11-26 09:46:19
44	28	10	2022-03-07 14:15:53	2022-03-07 14:15:53
45	32	10	2022-03-07 14:15:53	2022-03-07 14:15:53
46	49	10	2022-03-07 14:15:53	2022-03-07 14:15:53
47	10	10	2022-03-07 14:17:54	2022-03-07 14:17:54
48	29	10	2022-03-07 14:25:37	2022-03-07 14:25:37
49	43	11	2022-04-02 08:24:29	2022-04-02 08:24:29
50	32	4	2023-04-13 13:07:25	2023-04-13 13:07:25
51	28	4	2023-04-13 16:17:17	2023-04-13 16:17:17
52	37	4	2023-04-13 16:17:17	2023-04-13 16:17:17
53	35	3	2025-02-05 07:55:05	2025-02-05 07:55:05
54	37	3	2025-02-05 07:55:05	2025-02-05 07:55:05
55	32	3	2025-11-19 10:14:50	2025-11-19 10:14:50
56	13	4	2025-12-04 09:07:08	2025-12-04 09:07:08
57	14	4	2025-12-04 09:07:08	2025-12-04 09:07:08
58	18	4	2025-12-04 09:07:08	2025-12-04 09:07:08
59	19	4	2025-12-04 09:07:08	2025-12-04 09:07:08
60	23	4	2025-12-04 09:07:08	2025-12-04 09:07:08
61	24	4	2025-12-04 09:07:08	2025-12-04 09:07:08
62	29	4	2025-12-04 09:07:08	2025-12-04 09:07:08
63	30	4	2025-12-04 09:07:08	2025-12-04 09:07:08
64	33	4	2025-12-04 09:07:08	2025-12-04 09:07:08
65	34	4	2025-12-04 09:07:08	2025-12-04 09:07:08
66	35	4	2025-12-04 09:07:08	2025-12-04 09:07:08
67	38	4	2025-12-04 09:07:08	2025-12-04 09:07:08
68	44	4	2025-12-04 09:07:08	2025-12-04 09:07:08
69	45	4	2025-12-04 09:07:08	2025-12-04 09:07:08
70	48	4	2025-12-04 09:07:08	2025-12-04 09:07:08
71	47	4	2025-12-04 09:07:08	2025-12-04 09:07:08
72	49	4	2025-12-04 09:07:08	2025-12-04 09:07:08
73	31	3	2025-12-04 09:24:05	2025-12-04 09:24:05
74	53	3	2025-12-04 09:24:05	2025-12-04 09:24:05
\.


--
-- TOC entry 3059 (class 0 OID 18860)
-- Dependencies: 209
-- Data for Name: permission_user; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.permission_user (id, permission_id, user_id, created_at, updated_at) FROM stdin;
\.


--
-- TOC entry 3061 (class 0 OID 18865)
-- Dependencies: 211
-- Data for Name: permissions; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.permissions (id, name, slug, description, created_at, updated_at) FROM stdin;
1	USUARIOS	users.index	Lista y navega todos los usuarios del sistema	2020-07-22 08:56:29	2020-07-22 08:56:29
2	Ver detalle de usuario	users.show	Ver detalle de cada usuario del sistema	2020-07-22 08:56:29	2020-07-22 08:56:29
3	Edición de usuarios	users.edit	Editar usuarios del sistema	2020-07-22 08:56:29	2020-07-22 08:56:29
4	Eliminar usuarios	users.destroy	Eliminar usuarios del sistema	2020-07-22 08:56:29	2020-07-22 08:56:29
5	ROLES	roles.index	Lista y navega todos los usuarios del sistema	2020-07-22 08:56:29	2020-07-22 08:56:29
6	Ver detalle de rol	roles.show	Ver detalle de cada usuario del sistema	2020-07-22 08:56:29	2020-07-22 08:56:29
7	Edición de roles	roles.edit	Editar usuarios del sistema	2020-07-22 08:56:29	2020-07-22 08:56:29
8	Eliminar roles	roles.destroy	Eliminar usuarios del sistema	2020-07-22 08:56:29	2020-07-22 08:56:29
9	Creación de roles	roles.create	Crear roles del sistema	2020-07-22 08:56:29	2020-07-22 08:56:29
10	DASHBOARD	dashboard.index	Dashboard del sistema	2020-07-22 08:56:29	2020-07-22 08:56:29
11	VER ACTAS PENDIENTES	asignaciones-actas-pendientes.index	Ver todas las asignaciones pendientes por cargar actas	2020-07-22 08:56:29	2020-07-22 08:56:29
12	ASIGNACIONES ACTIVAS	asignaciones-activas.index	Ver todas las asignacionmes activas 	2020-07-22 08:56:29	2020-07-22 08:56:29
13	SEDES	sedes.index	Lista y navega todos las sedes del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
14	Ver detalle de sede	sedes.show	Ver detalle de cada sede del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
15	Edición de sedes	sedes.edit	Editar sedes del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
16	Eliminar sedes	sedes.destroy	Eliminar sedes del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
17	Creación de sedes	sedes.create	Crear sedes del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
18	PROYECTOS	proyectos.index	Lista y navega todos las proyectos del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
19	Ver detalle de proyecto	proyectos.show	Ver detalle de cada proyecto del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
20	Edición de proyectos	proyectos.edit	Editar proyectos del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
21	Eliminar proyectos	proyectos.destroy	Eliminar proyectos del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
22	Creación de proyectos	proyectos.create	Crear proyectos del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
23	AREAS	areas.index	Lista y navega todos las areas del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
24	Ver detalle de proyecto	areas.show	Ver detalle de cada area del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
25	Edición de areas	areas.edit	Editar areas del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
26	Eliminar areas	areas.destroy	Eliminar areas del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
27	Creación de areas	areas.create	Crear areas del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
28	ACTIVOS	activos.index	Lista y navega todos las activos del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
29	Ver detalle de proyecto	activos.show	Ver detalle de cada activo del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
30	Edición de activos	activos.edit	Editar activos del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
31	Eliminar activos	activos.destroy	Eliminar activos del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
32	Creación de activos	activos.create	Crear activos del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
33	TIPOS ACTIVOS	tipos_activos.index	Lista y navega todos las tipos activos del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
34	Ver detalle de proyecto	tipos_activos.show	Ver detalle de cada tipo activo del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
35	Edición de tipos_activos	tipos_activos.edit	Editar tipos activos del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
36	Eliminar tipos_activos	tipos_activos.destroy	Eliminar tipos activos del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
37	Creación de tipos_activos	tipos_activos.create	Crear tipos_activos del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
38	CAMBIAR ESTADO ACTIVO	activos.cambiarestado	Cambiar estados de los activos	2020-07-22 08:56:30	2020-07-22 08:56:30
39	EMPLEADOS	empleados.index	Lista y navega todos las empleados del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
40	Ver detalle de empleado	empleados.show	Ver detalle de cada empleado del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
41	Edición de empleados	empleados.edit	Editar empleados del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
42	Eliminar empleados	empleados.destroy	Eliminar empleados del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
43	Creación de empleados	empleados.create	Crear empleados del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
44	CREAR ASIGNACIONES	asignaciones.store	Crear asignaciones del sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
45	GENERAR ACTA	asignaciones.pdf	Generar acta de entrega	2020-07-22 08:56:30	2020-07-22 08:56:30
46	SUBIR ACTA	asignaciones.subirActa	Cargar acta en el sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
48	MOVIMIENTOS	movimientos.store	Hacer movimientos en el sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
47	DEVOLUCIONES	detalles.devolucion	Hacer devoluciones en el sistema	2020-07-22 08:56:30	2020-07-22 08:56:30
49	REPORTE EXCEL ACTIVOS	reportes-activos.reportesActivos	Exportar archivos de Excel de activos de inventario.	2020-08-21 08:39:45	2020-08-21 08:39:45
50	Buscar usuarios en Formulario	users.formBuscar	Buscar usuarios del sistema	2021-04-19 11:23:22	2021-04-19 11:25:43
51	Ver resultados de búsqueda de usuarios	users.buscar	Ver resultados de búsqueda de usuarios	2021-04-19 11:26:16	2021-04-19 11:26:16
52	Importar usuarios	users.importar	Importar usuarios al sistema	2021-04-19 11:27:22	2021-04-19 11:27:22
53	Tiempos de vida útil	tipos-vida-util.index	Gestionar el tiempo de vida útil de los PC y portátil	2021-11-18 10:25:45	2021-11-18 10:25:45
\.


--
-- TOC entry 3063 (class 0 OID 18873)
-- Dependencies: 213
-- Data for Name: role_user; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.role_user (id, role_id, user_id, created_at, updated_at) FROM stdin;
1	1	1	\N	\N
10	3	8	2020-08-31 10:32:15	2020-08-31 10:32:15
12	3	10	2021-01-04 11:43:17	2021-01-04 11:43:17
19	3	16	2021-08-30 04:22:26	2021-08-30 04:22:26
21	7	16	2021-11-18 10:26:00	2021-11-18 10:26:00
23	3	18	2022-03-07 08:39:18	2022-03-07 08:39:18
25	10	15	2022-03-07 14:18:41	2022-03-07 14:18:41
27	11	16	2022-04-02 08:25:23	2022-04-02 08:25:23
30	3	21	2022-08-01 10:35:00	2022-08-01 10:35:00
44	1	28	2023-04-13 13:06:17	2023-04-13 13:06:17
45	6	28	2023-04-13 13:06:17	2023-04-13 13:06:17
46	7	28	2023-04-13 13:06:17	2023-04-13 13:06:17
49	3	28	2023-04-21 11:41:47	2023-04-21 11:41:47
50	11	28	2023-04-21 11:41:47	2023-04-21 11:41:47
53	3	31	2024-02-09 16:24:20	2024-02-09 16:24:20
54	3	32	2024-05-27 07:55:02	2024-05-27 07:55:02
61	4	21	2024-11-20 11:12:12	2024-11-20 11:12:12
62	1	21	2024-11-20 11:12:12	2024-11-20 11:12:12
63	6	21	2024-11-20 11:12:12	2024-11-20 11:12:12
64	7	21	2024-11-20 11:12:12	2024-11-20 11:12:12
65	10	21	2024-11-20 11:12:12	2024-11-20 11:12:12
66	11	21	2024-11-20 11:12:12	2024-11-20 11:12:12
67	4	18	2024-11-20 11:12:31	2024-11-20 11:12:31
68	1	18	2024-11-20 11:12:31	2024-11-20 11:12:31
69	6	18	2024-11-20 11:12:31	2024-11-20 11:12:31
70	7	18	2024-11-20 11:12:31	2024-11-20 11:12:31
71	10	18	2024-11-20 11:12:31	2024-11-20 11:12:31
72	11	18	2024-11-20 11:12:31	2024-11-20 11:12:31
73	4	10	2024-11-20 11:12:46	2024-11-20 11:12:46
74	1	10	2024-11-20 11:12:46	2024-11-20 11:12:46
75	6	10	2024-11-20 11:12:46	2024-11-20 11:12:46
76	7	10	2024-11-20 11:12:46	2024-11-20 11:12:46
77	10	10	2024-11-20 11:12:46	2024-11-20 11:12:46
78	11	10	2024-11-20 11:12:46	2024-11-20 11:12:46
79	3	35	2024-12-17 07:59:11	2024-12-17 07:59:11
80	3	36	2024-12-26 08:09:31	2024-12-26 08:09:31
82	3	38	2025-01-21 15:03:37	2025-01-21 15:03:37
86	1	36	2025-02-03 12:50:46	2025-02-03 12:50:46
99	3	41	2025-12-04 09:29:47	2025-12-04 09:29:47
100	3	42	2025-12-22 16:57:51	2025-12-22 16:57:51
\.


--
-- TOC entry 3065 (class 0 OID 18878)
-- Dependencies: 215
-- Data for Name: roles; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.roles (id, name, slug, description, created_at, updated_at, special) FROM stdin;
4	Pruebas	pruebas	\N	2020-07-23 14:08:40	2020-07-23 14:08:40	\N
3	Técnico	tecnico	Permisos de técnico de sistemas	2020-07-22 08:58:02	2020-08-20 18:52:27	\N
1	Admin	admin	Administrador	2020-07-22 08:56:29	2020-08-20 18:53:03	all-access
6	Administración de usuarios	administracion-de-usuarios	\N	2021-04-19 10:57:31	2021-04-19 10:57:31	\N
7	Tiempos de vida útil	tiempos-de-vida-util	\N	2021-11-18 10:24:33	2021-11-18 10:24:33	\N
10	Perfil area administrativa	perfil-area-administrativa	\N	2022-03-07 14:15:53	2022-03-07 14:17:49	\N
11	Crear empleados externos	Crear-externos	Crear externos para asignación de activos	2022-04-02 08:24:29	2022-04-04 08:15:03	\N
\.


--
-- TOC entry 3067 (class 0 OID 18887)
-- Dependencies: 217
-- Data for Name: users; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.users (id, name, description, cargo_id, email, username, phone, password, remember_token, created_at, updated_at) FROM stdin;
16	Usuario Prueba	\N	50	\N	usuario.prueba	\N	\N	\N	2021-08-30 04:22:11	2021-08-30 04:22:26
8	Julio Castillo	\N	54	jcastillo@acielcolombia.com	julio.castillo	\N	\N	\N	2020-08-31 10:31:47	2020-08-31 10:32:15
28	Sigilfredo lara	\N	87	\N	sigilfredo.lara	\N	\N	\N	2023-04-13 13:05:42	2023-04-13 13:06:17
1	Daniel Pinilla	1127578413	90	dpinilla@acielcolombia.com	daniel.pinilla			mHKiFbuV1AfRkEbpJP8iKlIt5emAk8QHoqN8fXCQucbDIQsdf3GBT75IX3tb	\N	2022-03-17 16:02:08
15	William Alfonso Trujillo Alvino	\N	60	supervisoradministrativo@acielcolombia.com	william.trujillo	\N	\N	\N	2021-08-18 11:37:44	2021-10-15 21:17:06
36	Luis Angel Sarmiento Díaz	\N	50	\N	luis.sarmiento	\N	\N	\N	2024-12-26 08:09:03	2024-12-26 08:09:31
31	Anyie Lorena Aguirre Aguirre	\N	50	aaguirre@aciel.co	anyie.aguirre	\N	\N	\N	2024-02-09 16:23:59	2024-02-09 16:24:20
21	David Alejandro Claros Pena	\N	50	dclaros@acielcolombia.com	david.claros	\N	\N	\N	2022-08-01 10:26:52	2022-08-01 10:35:00
32	Andres Hernando Ramos Rodriguez	\N	44	aramos@aciel.co	andres.ramos	\N	\N	\N	2024-05-27 07:54:16	2024-05-27 07:55:43
18	Jose Luis Pineros Barreto	\N	50	jpineros@acielcolombia.com	jose.pineros	\N	\N	\N	2022-03-07 08:38:47	2022-04-11 09:37:47
38	Victor Manuel Escobar	\N	50	vescobar@aciel.co	victor.escobar	\N	\N	\N	2025-01-21 15:01:39	2025-02-05 07:54:00
10	Johan Nicolas Rojas Jimenez	\N	50	jrojas@acielcolombia.com	johan.rojas	\N	\N	\N	2021-01-04 11:43:04	2022-11-05 12:25:21
41	Anderson Ivan Forero Ramírez	\N	50	andiforero@soy.sena.edu.co	anderson.forero	\N	\N	\N	2025-12-04 08:59:44	2025-12-04 09:29:15
42	Yoimer Andres Manyoma Ramirez	\N	50	yoimermanyoma32@gmail.com	yoimer.manyoma	\N	\N	\N	2025-12-22 16:56:57	2025-12-22 16:57:51
35	Brayan Esteban Gutierrez Silva	\N	50	bgutierrez@aciel.co	brayan.gutierrez	\N	\N	\N	2024-12-17 07:58:42	2026-01-27 16:01:08
\.


--
-- TOC entry 3083 (class 0 OID 0)
-- Dependencies: 204
-- Name: failed_jobs_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.failed_jobs_id_seq', 1, false);


--
-- TOC entry 3084 (class 0 OID 0)
-- Dependencies: 206
-- Name: migrations_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.migrations_id_seq', 194, true);


--
-- TOC entry 3085 (class 0 OID 0)
-- Dependencies: 208
-- Name: permission_role_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.permission_role_id_seq', 74, true);


--
-- TOC entry 3086 (class 0 OID 0)
-- Dependencies: 210
-- Name: permission_user_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.permission_user_id_seq', 1, false);


--
-- TOC entry 3087 (class 0 OID 0)
-- Dependencies: 212
-- Name: permissions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.permissions_id_seq', 53, true);


--
-- TOC entry 3088 (class 0 OID 0)
-- Dependencies: 214
-- Name: role_user_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.role_user_id_seq', 100, true);


--
-- TOC entry 3089 (class 0 OID 0)
-- Dependencies: 216
-- Name: roles_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.roles_id_seq', 11, true);


--
-- TOC entry 3090 (class 0 OID 0)
-- Dependencies: 218
-- Name: users_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.users_id_seq', 42, true);


--
-- TOC entry 2889 (class 2606 OID 18904)
-- Name: cache cache_key_unique; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.cache
    ADD CONSTRAINT cache_key_unique UNIQUE (key);


--
-- TOC entry 2891 (class 2606 OID 18906)
-- Name: failed_jobs failed_jobs_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.failed_jobs
    ADD CONSTRAINT failed_jobs_pkey PRIMARY KEY (id);


--
-- TOC entry 2893 (class 2606 OID 18908)
-- Name: migrations migrations_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.migrations
    ADD CONSTRAINT migrations_pkey PRIMARY KEY (id);


--
-- TOC entry 2896 (class 2606 OID 18910)
-- Name: permission_role permission_role_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.permission_role
    ADD CONSTRAINT permission_role_pkey PRIMARY KEY (id);


--
-- TOC entry 2900 (class 2606 OID 18912)
-- Name: permission_user permission_user_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.permission_user
    ADD CONSTRAINT permission_user_pkey PRIMARY KEY (id);


--
-- TOC entry 2903 (class 2606 OID 18914)
-- Name: permissions permissions_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.permissions
    ADD CONSTRAINT permissions_pkey PRIMARY KEY (id);


--
-- TOC entry 2905 (class 2606 OID 18916)
-- Name: permissions permissions_slug_unique; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.permissions
    ADD CONSTRAINT permissions_slug_unique UNIQUE (slug);


--
-- TOC entry 2907 (class 2606 OID 18918)
-- Name: role_user role_user_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.role_user
    ADD CONSTRAINT role_user_pkey PRIMARY KEY (id);


--
-- TOC entry 2911 (class 2606 OID 18920)
-- Name: roles roles_name_unique; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.roles
    ADD CONSTRAINT roles_name_unique UNIQUE (name);


--
-- TOC entry 2913 (class 2606 OID 18922)
-- Name: roles roles_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.roles
    ADD CONSTRAINT roles_pkey PRIMARY KEY (id);


--
-- TOC entry 2915 (class 2606 OID 18924)
-- Name: roles roles_slug_unique; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.roles
    ADD CONSTRAINT roles_slug_unique UNIQUE (slug);


--
-- TOC entry 2917 (class 2606 OID 18926)
-- Name: users users_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_pkey PRIMARY KEY (id);


--
-- TOC entry 2919 (class 2606 OID 18928)
-- Name: users users_username_unique; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_username_unique UNIQUE (username);


--
-- TOC entry 2894 (class 1259 OID 18929)
-- Name: permission_role_permission_id_index; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX permission_role_permission_id_index ON public.permission_role USING btree (permission_id);


--
-- TOC entry 2897 (class 1259 OID 18930)
-- Name: permission_role_role_id_index; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX permission_role_role_id_index ON public.permission_role USING btree (role_id);


--
-- TOC entry 2898 (class 1259 OID 18931)
-- Name: permission_user_permission_id_index; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX permission_user_permission_id_index ON public.permission_user USING btree (permission_id);


--
-- TOC entry 2901 (class 1259 OID 18932)
-- Name: permission_user_user_id_index; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX permission_user_user_id_index ON public.permission_user USING btree (user_id);


--
-- TOC entry 2908 (class 1259 OID 18933)
-- Name: role_user_role_id_index; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX role_user_role_id_index ON public.role_user USING btree (role_id);


--
-- TOC entry 2909 (class 1259 OID 18934)
-- Name: role_user_user_id_index; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX role_user_user_id_index ON public.role_user USING btree (user_id);


--
-- TOC entry 2920 (class 2606 OID 18935)
-- Name: permission_role permission_role_permission_id_foreign; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.permission_role
    ADD CONSTRAINT permission_role_permission_id_foreign FOREIGN KEY (permission_id) REFERENCES public.permissions(id) ON DELETE CASCADE;


--
-- TOC entry 2921 (class 2606 OID 18940)
-- Name: permission_role permission_role_role_id_foreign; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.permission_role
    ADD CONSTRAINT permission_role_role_id_foreign FOREIGN KEY (role_id) REFERENCES public.roles(id) ON DELETE CASCADE;


--
-- TOC entry 2922 (class 2606 OID 18945)
-- Name: permission_user permission_user_permission_id_foreign; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.permission_user
    ADD CONSTRAINT permission_user_permission_id_foreign FOREIGN KEY (permission_id) REFERENCES public.permissions(id) ON DELETE CASCADE;


--
-- TOC entry 2923 (class 2606 OID 18950)
-- Name: permission_user permission_user_user_id_foreign; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.permission_user
    ADD CONSTRAINT permission_user_user_id_foreign FOREIGN KEY (user_id) REFERENCES public.users(id) ON DELETE CASCADE;


--
-- TOC entry 2924 (class 2606 OID 18955)
-- Name: role_user role_user_role_id_foreign; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.role_user
    ADD CONSTRAINT role_user_role_id_foreign FOREIGN KEY (role_id) REFERENCES public.roles(id) ON DELETE CASCADE;


--
-- TOC entry 2925 (class 2606 OID 18960)
-- Name: role_user role_user_user_id_foreign; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.role_user
    ADD CONSTRAINT role_user_user_id_foreign FOREIGN KEY (user_id) REFERENCES public.users(id) ON DELETE CASCADE;


--
-- TOC entry 3074 (class 0 OID 0)
-- Dependencies: 6
-- Name: SCHEMA public; Type: ACL; Schema: -; Owner: postgres
--

REVOKE USAGE ON SCHEMA public FROM PUBLIC;
GRANT ALL ON SCHEMA public TO PUBLIC;


-- Completed on 2026-11-30 12:51:52

--
-- PostgreSQL database dump complete
--

\unrestrict 7vaRMxjZIoteiBfDZ3eXcXZxt8IwEMhoIMdKYTSfhphzKoAwcQ5a6p2kMNnqkif

