--
-- PostgreSQL database dump
--

\restrict DgBgzYWiThfR1misOYHRKbEaiUp1a25xs3cQM3w7pPJ6OVWxygydHUmIkzSJu10

-- Dumped from database version 18.4
-- Dumped by pg_dump version 18.4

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
-- Data for Name: permissions; Type: TABLE DATA; Schema: public; Owner: -
--

INSERT INTO public.permissions (id, code, description) OVERRIDING SYSTEM VALUE VALUES (1, 'USERS_VIEW', 'Consultar usuarios');
INSERT INTO public.permissions (id, code, description) OVERRIDING SYSTEM VALUE VALUES (2, 'USERS_CREATE', 'Crear usuarios');
INSERT INTO public.permissions (id, code, description) OVERRIDING SYSTEM VALUE VALUES (3, 'USERS_UPDATE', 'Modificar usuarios');
INSERT INTO public.permissions (id, code, description) OVERRIDING SYSTEM VALUE VALUES (4, 'USERS_TOGGLE', 'Activar o desactivar usuarios');
INSERT INTO public.permissions (id, code, description) OVERRIDING SYSTEM VALUE VALUES (5, 'CLIENTS_VIEW', 'Consultar clientes');
INSERT INTO public.permissions (id, code, description) OVERRIDING SYSTEM VALUE VALUES (6, 'CLIENTS_CREATE', 'Registrar clientes');
INSERT INTO public.permissions (id, code, description) OVERRIDING SYSTEM VALUE VALUES (7, 'CLIENTS_UPDATE', 'Modificar clientes');
INSERT INTO public.permissions (id, code, description) OVERRIDING SYSTEM VALUE VALUES (8, 'COURIERS_VIEW', 'Consultar mensajeros');
INSERT INTO public.permissions (id, code, description) OVERRIDING SYSTEM VALUE VALUES (9, 'COURIERS_UPDATE', 'Modificar información de mensajeros');
INSERT INTO public.permissions (id, code, description) OVERRIDING SYSTEM VALUE VALUES (10, 'COURIERS_TOGGLE', 'Activar o desactivar mensajeros');
INSERT INTO public.permissions (id, code, description) OVERRIDING SYSTEM VALUE VALUES (11, 'SHIPMENTS_VIEW', 'Consultar domicilios');
INSERT INTO public.permissions (id, code, description) OVERRIDING SYSTEM VALUE VALUES (12, 'SHIPMENTS_CREATE', 'Crear domicilios');
INSERT INTO public.permissions (id, code, description) OVERRIDING SYSTEM VALUE VALUES (13, 'SHIPMENTS_ASSIGN', 'Asignar mensajeros a domicilios');
INSERT INTO public.permissions (id, code, description) OVERRIDING SYSTEM VALUE VALUES (14, 'SHIPMENTS_CANCEL', 'Cancelar domicilios');
INSERT INTO public.permissions (id, code, description) OVERRIDING SYSTEM VALUE VALUES (15, 'SHIPMENTS_AVAILABLE', 'Consultar domicilios disponibles');
INSERT INTO public.permissions (id, code, description) OVERRIDING SYSTEM VALUE VALUES (16, 'SHIPMENTS_TAKE', 'Tomar un domicilio disponible');
INSERT INTO public.permissions (id, code, description) OVERRIDING SYSTEM VALUE VALUES (17, 'SHIPMENTS_ASSIGNED', 'Consultar domicilios asignados');
INSERT INTO public.permissions (id, code, description) OVERRIDING SYSTEM VALUE VALUES (18, 'SHIPMENTS_PICKUP', 'Registrar recogida de un domicilio');
INSERT INTO public.permissions (id, code, description) OVERRIDING SYSTEM VALUE VALUES (19, 'SHIPMENTS_DELIVER', 'Registrar entrega de un domicilio');


--
-- Data for Name: roles; Type: TABLE DATA; Schema: public; Owner: -
--

INSERT INTO public.roles (id, name) OVERRIDING SYSTEM VALUE VALUES (1, 'ADMIN');
INSERT INTO public.roles (id, name) OVERRIDING SYSTEM VALUE VALUES (2, 'OPERADOR');
INSERT INTO public.roles (id, name) OVERRIDING SYSTEM VALUE VALUES (3, 'MENSAJERO');


--
-- Data for Name: roles_permissions; Type: TABLE DATA; Schema: public; Owner: -
--

INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (1, 1);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (1, 2);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (1, 3);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (1, 4);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (1, 5);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (1, 6);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (1, 7);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (1, 8);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (1, 9);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (1, 10);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (1, 11);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (1, 12);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (1, 13);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (1, 14);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (1, 15);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (1, 16);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (1, 17);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (1, 18);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (1, 19);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (2, 5);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (2, 6);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (2, 7);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (2, 8);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (2, 9);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (2, 10);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (2, 11);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (2, 12);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (2, 13);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (2, 14);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (3, 15);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (3, 16);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (3, 17);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (3, 18);
INSERT INTO public.roles_permissions (role_id, permission_id) VALUES (3, 19);


--
-- Name: permissions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.permissions_id_seq', 19, true);


--
-- Name: roles_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.roles_id_seq', 3, true);


--
-- PostgreSQL database dump complete
--

\unrestrict DgBgzYWiThfR1misOYHRKbEaiUp1a25xs3cQM3w7pPJ6OVWxygydHUmIkzSJu10

