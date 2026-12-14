// Configuración de los cuatro formularios de levantamiento de Stitch.
// Cada tipo conserva sus propias secciones, preguntas y opciones.

const yesNoUnknown = {
  unknownLabel: 'Desconocido',
}

export const formConfigs = {
  'desarrollo-humano': {
    id: 'desarrollo-humano',
    title: 'Desarrollo Humano y Social',
    shortTitle: 'Desarrollo humano',
    description: 'Caracterización de población, educación, salud, inclusión y prioridades del territorio.',
    sections: [
      {
        id: 1,
        title: 'Caracterización de la población',
        fields: [
          {
            key: 'population_total',
            label: 'Cantidad estimada de habitantes',
            type: 'number',
            placeholder: 'Ej. 2450',
            unknown: true,
            ...yesNoUnknown,
          },
          {
            key: 'family_conditions',
            label: 'Condiciones familiares predominantes',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'nuclear', label: 'Hogares nucleares (4–5 personas)' },
              { value: 'extensa', label: 'Hogares extensos o multigeneracionales' },
              { value: 'monoparental', label: 'Hogares monoparentales con alta dependencia' },
              { value: 'desconocido', label: 'Dato no disponible' },
            ],
          },
          {
            key: 'age_distribution',
            label: 'Distribución por edades predominante (selección múltiple)',
            type: 'checkboxes',
            full: true,
            columns: 3,
            options: [
              { value: 'primera_infancia', label: 'Primera infancia (0–5 años)' },
              { value: 'ninez', label: 'Niñez escolar (6–12 años)' },
              { value: 'jovenes', label: 'Adolescentes y jóvenes (13–24)' },
              { value: 'adultos', label: 'Adultos (25–59 años)' },
              { value: 'adulto_mayor', label: 'Personas mayores (60+ años)' },
              { value: 'desconocido', label: 'No disponible' },
            ],
          },
          {
            key: 'vulnerable_groups',
            label: 'Grupos vulnerables identificados en la comunidad',
            type: 'checkboxes',
            full: true,
            columns: 2,
            options: [
              { value: 'ninez_riesgo', label: 'Niñez y adolescencia en riesgo' },
              { value: 'mujeres_jefas', label: 'Mujeres jefas de hogar o gestantes' },
              { value: 'personas_discapacidad', label: 'Personas con discapacidad' },
              { value: 'adultos_mayores_solos', label: 'Adultos mayores sin red de cuidado' },
            ],
          },
        ],
      },
      {
        id: 2,
        title: 'Educación',
        fields: [
          {
            key: 'education_access',
            label: 'Acceso a centros educativos cercanos',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'completo', label: 'Sí, cubre inicial, primaria y secundaria' },
              { value: 'parcial', label: 'Parcial (solo primaria o niveles básicos)' },
              { value: 'limitado', label: 'Sin centro en la comunidad (traslado largo)' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'education_dropout_pct',
            label: 'Deserción escolar estimada (%)',
            type: 'number',
            placeholder: 'Ej. 15',
            unknown: true,
            unknownLabel: 'No disponible',
          },
          {
            key: 'education_attendance',
            label: 'Situación de asistencia y permanencia escolar',
            type: 'select',
            full: true,
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'regular', label: 'Asistencia regular en la mayoría de estudiantes' },
              { value: 'irregular', label: 'Asistencia irregular (trabajo, transporte o clima)' },
              { value: 'desercion_alta', label: 'Deserción elevada en secundaria o juventud' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'education_needs',
            label: 'Necesidades educativas y de formación prioritarias',
            type: 'checkboxes',
            full: true,
            columns: 2,
            options: [
              { value: 'refuerzo_escolar', label: 'Refuerzo escolar y lectura' },
              { value: 'alfabetizacion', label: 'Alfabetización de jóvenes y adultos' },
              { value: 'materiales_infra', label: 'Materiales, equipamiento o aulas' },
              { value: 'formacion_tecnica', label: 'Capacitación técnica y oficios' },
            ],
          },
        ],
      },
      {
        id: 3,
        title: 'Salud y bienestar',
        fields: [
          {
            key: 'health_access',
            label: 'Acceso a servicios médicos',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'permanente', label: 'Centro de salud cercano con atención regular' },
              { value: 'intermitente', label: 'Jornadas médicas esporádicas o sin medicamentos' },
              { value: 'sin_acceso', label: 'Sin servicios médicos locales' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'nutrition_status',
            label: 'Alimentación y nutrición',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'adecuada', label: 'Alimentación estable en la mayoría de hogares' },
              { value: 'vulnerable', label: 'Dificultad estacional o baja variedad nutricional' },
              { value: 'critica', label: 'Inseguridad alimentaria o desnutrición visible' },
              { value: 'desconocido', label: 'No disponible' },
            ],
          },
          {
            key: 'living_conditions',
            label: 'Condiciones generales de vida (agua, saneamiento, vivienda y entorno)',
            type: 'textarea',
            full: true,
            placeholder:
              'Ej. Acceso intermitente a agua segura y saneamiento básico limitado en sectores altos (o indicar si falta relevar).',
          },
        ],
      },
      {
        id: 4,
        title: 'Inclusión y protección social',
        fields: [
          {
            key: 'disability_care',
            label: 'Atención a personas con discapacidad',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'adecuada', label: 'Existen servicios y accesibilidad básica' },
              { value: 'parcial', label: 'Atención parcial con barreras de movilidad' },
              { value: 'nula', label: 'Sin atención ni espacios accesibles' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'social_programs_access',
            label: 'Acceso a programas sociales',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'amplio', label: 'Cobertura amplia en familias elegibles' },
              { value: 'limitado', label: 'Cobertura baja o trámites complejos' },
              { value: 'nulo', label: 'Sin presencia de programas sociales' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'equal_opportunities',
            label: 'Igualdad de oportunidades y barreras observadas',
            type: 'text',
            placeholder: 'Ej. Brecha de participación juvenil o femenina',
          },
          {
            key: 'support_networks',
            label: 'Redes de apoyo comunitarias o institucionales',
            type: 'text',
            placeholder: 'Ej. Comité vecinal, iglesia local, escuela',
          },
        ],
      },
      {
        id: 5,
        title: 'Problemas y necesidades prioritarias',
        fields: [
          {
            key: 'priority_problems',
            label: 'Principales problemas identificados',
            type: 'textarea',
            full: true,
            placeholder: 'Ej. Deserción escolar en secundaria y falta de atención médica preventiva.',
          },
          {
            key: 'affected_population',
            label: 'Población afectada',
            type: 'text',
            placeholder: 'Ej. 180 jóvenes y 95 familias del sector norte',
          },
          {
            key: 'possible_causes',
            label: 'Posibles causas',
            type: 'text',
            placeholder: 'Ej. Falta de transporte, ingresos bajos y escasez docente',
          },
          {
            key: 'intervention_needs',
            label: 'Necesidades de intervención',
            type: 'textarea',
            placeholder: 'Ej. Tutorías escolares, jornadas de salud y orientación familiar.',
          },
          {
            key: 'available_resources',
            label: 'Recursos disponibles en la comunidad',
            type: 'textarea',
            placeholder: 'Ej. Casa comunal, 4 voluntarios y apoyo de la escuela local.',
          },
        ],
      },
    ],
  },

  'desarrollo-comunitario': {
    id: 'desarrollo-comunitario',
    title: 'Desarrollo Comunitario y Territorial',
    shortTitle: 'Desarrollo comunitario',
    description: 'Caracterización territorial, organización, infraestructura, servicios y prioridades.',
    sections: [
      {
        id: 1,
        title: 'Caracterización territorial',
        fields: [
          {
            key: 'location',
            label: 'Ubicación territorial (municipio, cantón, barrio o sector)',
            type: 'text',
            full: true,
            placeholder: 'Ej. Cantón San Miguel, Sector El Mirador',
          },
          {
            key: 'population_total',
            label: 'Cantidad estimada de habitantes',
            type: 'number',
            placeholder: 'Ej. 3200',
            unknown: true,
            ...yesNoUnknown,
          },
          {
            key: 'housing_count',
            label: 'Cantidad aproximada de viviendas',
            type: 'number',
            placeholder: 'Ej. 740',
            unknown: true,
            ...yesNoUnknown,
          },
          {
            key: 'community_characteristics',
            label: 'Características principales de la comunidad (entorno, acceso, riesgos o dinámica territorial)',
            type: 'textarea',
            full: true,
            placeholder: 'Ej. Asentamiento periurbano en ladera, con crecimiento reciente y acceso por calle de tierra.',
          },
        ],
      },
      {
        id: 2,
        title: 'Organización y participación',
        fields: [
          {
            key: 'community_orgs',
            label: 'Asociaciones, juntas comunales y comités presentes (selección múltiple)',
            type: 'checkboxes',
            full: true,
            columns: 2,
            options: [
              { value: 'junta_comunal', label: 'Junta comunal o patronato' },
              { value: 'comites_agua_infra', label: 'Comités de agua, caminos o riesgo' },
              { value: 'asociaciones_vecinales', label: 'Asociaciones juveniles, mujeres o deportivas' },
              { value: 'sin_organizacion', label: 'Sin organizaciones activas / desconocido' },
            ],
          },
          {
            key: 'leadership',
            label: 'Liderazgo local',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'activo', label: 'Liderazgo activo y reconocido por la comunidad' },
              { value: 'disperso', label: 'Liderazgos dispersos o con poca coordinación' },
              { value: 'escaso', label: 'Escaso liderazgo o baja renovación' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'participation',
            label: 'Nivel de participación ciudadana',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'alta', label: 'Alta participación en asambleas y faenas' },
              { value: 'moderada', label: 'Participación moderada ante temas puntuales' },
              { value: 'baja', label: 'Baja participación o apatía vecinal' },
              { value: 'desconocido', label: 'No disponible' },
            ],
          },
        ],
      },
      {
        id: 3,
        title: 'Infraestructura y vivienda',
        fields: [
          {
            key: 'roads',
            label: 'Estado de calles y caminos',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'pavimentadas', label: 'Transitables todo el año / pavimentadas' },
              { value: 'deterioro', label: 'Deterioro parcial o baches frecuentes' },
              { value: 'sin_pavimentar', label: 'Sin pavimentar / intransitables en lluvia' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'housing',
            label: 'Condiciones habitacionales predominantes',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'consolidada', label: 'Vivienda consolidada con materiales durables' },
              { value: 'mixta', label: 'Mixta (déficit de pisos, techos o hacinamiento)' },
              { value: 'precaria', label: 'Vivienda precaria o en zona de riesgo' },
              { value: 'desconocido', label: 'No disponible' },
            ],
          },
          {
            key: 'public_spaces',
            label: 'Espacios públicos (parques, canchas, plazas)',
            type: 'text',
            placeholder: 'Ej. Una cancha sin iluminación y sin áreas verdes',
          },
          {
            key: 'community_infrastructure',
            label: 'Infraestructura comunitaria (casa comunal, salones)',
            type: 'text',
            placeholder: 'Ej. Casa comunal en uso, requiere techo nuevo',
          },
        ],
      },
      {
        id: 4,
        title: 'Servicios básicos',
        fields: [
          {
            key: 'water',
            label: 'Acceso a agua potable',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'continua', label: 'Red domiciliaria continua' },
              { value: 'racionada', label: 'Racionada o por días' },
              { value: 'sin_red', label: 'Sin red (pozos o pipas)' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'electricity',
            label: 'Electricidad y alumbrado',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'completa', label: 'Cobertura eléctrica completa' },
              { value: 'parcial', label: 'Cobertura parcial / sin alumbrado' },
              { value: 'sin_red', label: 'Cortes frecuentes o sin red' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'sanitation',
            label: 'Saneamiento y drenajes',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'alcantarillado', label: 'Red de alcantarillado' },
              { value: 'fosas', label: 'Fosas sépticas o letrinas' },
              { value: 'vertido', label: 'Vertido abierto o déficit severo' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'waste',
            label: 'Recolección de residuos',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'regular', label: 'Recolección municipal regular' },
              { value: 'esporadica', label: 'Esporádica o solo en vías principales' },
              { value: 'sin_servicio', label: 'Sin servicio (quema o botaderos)' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'connectivity',
            label: 'Conectividad (telefonía e internet)',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'disponible', label: 'Señal móvil e internet disponibles' },
              { value: 'intermitente', label: 'Señal intermitente o solo datos móviles' },
              { value: 'sin_cobertura', label: 'Sin cobertura en gran parte del sector' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
        ],
      },
      {
        id: 5,
        title: 'Problemas y necesidades prioritarias',
        fields: [
          {
            key: 'priority_deficits',
            label: 'Principales deficiencias territoriales identificadas',
            type: 'textarea',
            full: true,
            placeholder: 'Ej. Falta de drenaje pluvial en calle principal y racionamiento de agua potable.',
          },
          {
            key: 'affected_population',
            label: 'Población afectada',
            type: 'text',
            placeholder: 'Ej. 260 familias de la zona baja',
          },
          {
            key: 'identified_causes',
            label: 'Causas identificadas',
            type: 'text',
            placeholder: 'Ej. Crecimiento sin planificación y falta de inversión municipal',
          },
          {
            key: 'intervention_needs',
            label: 'Necesidades de intervención',
            type: 'textarea',
            placeholder: 'Ej. Mejoramiento de acceso vial, comité de gestión hídrica y alumbrado.',
          },
          {
            key: 'available_resources',
            label: 'Recursos disponibles en el territorio',
            type: 'textarea',
            placeholder: 'Ej. Junta comunal activa, mano de obra vecinal y terreno municipal.',
          },
        ],
      },
    ],
  },

  'desarrollo-economico': {
    id: 'desarrollo-economico',
    title: 'Desarrollo Económico y Productivo',
    shortTitle: 'Desarrollo económico',
    description: 'Caracterización económica, empleo, emprendimiento, recursos y oportunidades.',
    sections: [
      {
        id: 1,
        title: 'Caracterización económica',
        fields: [
          {
            key: 'main_activities',
            label: 'Actividades económicas principales de la comunidad (selección múltiple)',
            type: 'checkboxes',
            full: true,
            columns: 3,
            options: [
              { value: 'agricultura_ganaderia', label: 'Agricultura y ganadería' },
              { value: 'comercio_local', label: 'Comercio minorista y abarrotes' },
              { value: 'oficios_construccion', label: 'Oficios y construcción' },
              { value: 'manufactura_artesania', label: 'Artesanía, textil o alimentos' },
              { value: 'servicios_transporte', label: 'Servicios, turismo o transporte' },
              { value: 'desconocido', label: 'No disponible' },
            ],
          },
          {
            key: 'income_sources',
            label: 'Fuentes de ingresos predominantes en los hogares',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'cuenta_propia', label: 'Trabajo por cuenta propia / comercio' },
              { value: 'jornales', label: 'Jornales agrícolas o trabajo temporal' },
              { value: 'asalariado', label: 'Empleo asalariado fuera de la comunidad' },
              { value: 'mixto', label: 'Mixto (actividad local y remesas)' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'predominant_occupations',
            label: 'Ocupaciones predominantes',
            type: 'text',
            placeholder: 'Ej. Productores agrícolas, vendedores ambulantes, albañiles',
          },
          {
            key: 'economic_characteristics',
            label: 'Características económicas generales de la comunidad (estacionalidad, dinamismo)',
            type: 'textarea',
            full: true,
            placeholder:
              'Ej. Economía dependiente de cosechas estacionales con baja circulación monetaria en época seca.',
          },
        ],
      },
      {
        id: 2,
        title: 'Empleo y capacidades',
        fields: [
          {
            key: 'employment_situation',
            label: 'Situación laboral predominante',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'continua', label: 'Mayoría con ocupación continua' },
              { value: 'informal', label: 'Predominio de informalidad o subempleo' },
              { value: 'desempleo', label: 'Alto desempleo juvenil y femenino' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'data_quality',
            label: 'Respaldo de los datos laborales',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'estimado', label: 'Dato estimado (percepción o sondeo)' },
              { value: 'verificado', label: 'Dato verificado (censo o registro oficial)' },
              { value: 'pendiente', label: 'Pendiente de verificar' },
            ],
          },
          {
            key: 'informality_pct',
            label: 'Desempleo / informalidad estimada (%)',
            type: 'number',
            placeholder: 'Ej. 65',
            unknown: true,
            unknownLabel: 'Desconocido',
          },
          {
            key: 'employment_opportunities',
            label: 'Oportunidades de empleo identificadas',
            type: 'text',
            placeholder: 'Ej. Demanda en agroindustria cercana y servicios técnicos',
          },
          {
            key: 'training_needs',
            label: 'Necesidades de capacitación prioritarias (selección múltiple)',
            type: 'checkboxes',
            full: true,
            columns: 2,
            options: [
              { value: 'oficios_tecnicos', label: 'Oficios técnicos y mantenimiento' },
              { value: 'gestion_negocios', label: 'Gestión de pequeños negocios y costos' },
              { value: 'produccion_sostenible', label: 'Técnicas agrícolas o transformación de alimentos' },
              { value: 'habilidades_digitales', label: 'Habilidades digitales y ventas' },
            ],
          },
        ],
      },
      {
        id: 3,
        title: 'Actividades productivas y emprendimiento',
        fields: [
          {
            key: 'existing_businesses_count',
            label: 'Negocios o unidades productivas existentes',
            type: 'number',
            placeholder: 'Ej. 35',
            unknown: true,
            unknownLabel: 'Desconocido',
          },
          {
            key: 'entrepreneurship_status',
            label: 'Estado de los emprendimientos locales',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'activos', label: 'Emprendimientos activos con clientela estable' },
              { value: 'incipientes', label: 'Iniciativas familiares incipientes o informales' },
              { value: 'escasos', label: 'Muy pocos emprendimientos por falta de apoyo' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'local_production',
            label: 'Producción local principal (bienes o servicios)',
            type: 'text',
            placeholder: 'Ej. Hortalizas, lácteos artesanales, panadería y costura',
          },
          {
            key: 'new_productive_opportunities',
            label: 'Oportunidades de nuevas actividades productivas',
            type: 'text',
            placeholder: 'Ej. Valor agregado a frutas locales, talleres comunitarios',
          },
        ],
      },
      {
        id: 4,
        title: 'Recursos y comercialización',
        fields: [
          {
            key: 'financing_access',
            label: 'Acceso a financiamiento o capital semilla',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'accesible', label: 'Cooperativas o microcréditos accesibles' },
              { value: 'dificil', label: 'Requisitos difíciles o tasas altas' },
              { value: 'sin_acceso', label: 'Sin acceso a financiamiento formal' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'tools_availability',
            label: 'Disponibilidad de herramientas y equipos',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'suficiente', label: 'Equipamiento básico suficiente' },
              { value: 'insuficiente', label: 'Equipos insuficientes o deteriorados' },
              { value: 'carencia', label: 'Carencia crítica de maquinaria o insumos' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'productive_resources',
            label: 'Recursos productivos locales (tierras, talleres, materias primas)',
            type: 'text',
            placeholder: 'Ej. Parcelas comunales, agua de riego y centro de acopio',
          },
          {
            key: 'market_access',
            label: 'Transporte y acceso a mercados',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'bueno', label: 'Buen transporte y venta directa en mercados' },
              { value: 'intermediarios', label: 'Dependencia de intermediarios o flete caro' },
              { value: 'dificultad', label: 'Dificultad severa para sacar producción' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
        ],
      },
      {
        id: 5,
        title: 'Problemas y oportunidades prioritarias',
        fields: [
          {
            key: 'economic_barriers',
            label: 'Principales barreras económicas identificadas',
            type: 'textarea',
            full: true,
            placeholder:
              'Ej. Baja diversificación productiva, falta de financiamiento y altos costos de traslado.',
          },
          {
            key: 'affected_population',
            label: 'Población afectada',
            type: 'text',
            placeholder: 'Ej. 140 jóvenes sin empleo y 60 pequeños productores',
          },
          {
            key: 'identified_causes',
            label: 'Causas identificadas',
            type: 'text',
            placeholder: 'Ej. Escasa formación técnica y venta sin valor agregado',
          },
          {
            key: 'economic_opportunities',
            label: 'Oportunidades de desarrollo económico',
            type: 'textarea',
            placeholder: 'Ej. Asociatividad de productores, feria semanal y capacitación en oficios.',
          },
          {
            key: 'available_resources',
            label: 'Recursos disponibles en la comunidad',
            type: 'textarea',
            placeholder: 'Ej. Cooperativa local, espacio para mercado y red de emprendedoras.',
          },
        ],
      },
    ],
  },

  'medio-ambiente-habitat': {
    id: 'medio-ambiente-habitat',
    title: 'Medio Ambiente y Hábitat',
    shortTitle: 'Medio ambiente y hábitat',
    description: 'Caracterización ambiental, agua, residuos, ecosistemas y riesgos del territorio.',
    sections: [
      {
        id: 1,
        title: 'Caracterización ambiental',
        fields: [
          {
            key: 'intervention_location',
            label: 'Ubicación del área de intervención',
            type: 'text',
            full: true,
            placeholder: 'Ej. Cuenca baja del río San Miguel, sector norte',
          },
          {
            key: 'surroundings',
            label: 'Características del entorno',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'urbano', label: 'Entorno urbano o periurbano' },
              { value: 'rural', label: 'Zona rural agrícola o ganadera' },
              { value: 'ladera', label: 'Ladera, montaña o zona boscosa' },
              { value: 'ribera', label: 'Zona ribereña, humedal o costera' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'natural_resources',
            label: 'Recursos naturales existentes (selección múltiple)',
            type: 'checkboxes',
            full: true,
            columns: 3,
            options: [
              { value: 'fuentes_agua', label: 'Ríos, quebradas o nacientes' },
              { value: 'bosques_vegetacion', label: 'Bosques o vegetación nativa' },
              { value: 'suelos_fertiles', label: 'Suelos agrícolas o de cultivo' },
              { value: 'fauna_biodiversidad', label: 'Fauna silvestre o polinizadores' },
              { value: 'areas_protegidas', label: 'Humedales o zonas de reserva' },
              { value: 'desconocido', label: 'No disponible' },
            ],
          },
          {
            key: 'environmental_conditions',
            label: 'Condiciones ambientales generales',
            type: 'textarea',
            full: true,
            placeholder:
              'Ej. Clima cálido seco con pérdida progresiva de cobertura vegetal en las márgenes del río.',
          },
        ],
      },
      {
        id: 2,
        title: 'Agua y saneamiento',
        fields: [
          {
            key: 'water_availability',
            label: 'Disponibilidad de agua',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'continua', label: 'Abastecimiento continuo todo el año' },
              { value: 'intermitente', label: 'Suministro intermitente o racionado' },
              { value: 'escasez', label: 'Escasez severa en época seca' },
              { value: 'sin_red', label: 'Sin red de agua (pozos, pipas o río)' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'water_quality',
            label: 'Calidad del agua',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'potable', label: 'Apta para consumo (tratada o potable)' },
              { value: 'turbia', label: 'Turbiedad, olor o sedimentos ocasionales' },
              { value: 'contaminada', label: 'Sin tratamiento o con contaminación evidente' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'wastewater_management',
            label: 'Aguas residuales',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'tratamiento', label: 'Alcantarillado con tratamiento' },
              { value: 'fosas', label: 'Fosas sépticas o letrinas' },
              { value: 'descarga', label: 'Descarga directa a quebradas, calles o suelo' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'drainage_and_sanitation',
            label: 'Drenajes y saneamiento',
            type: 'text',
            full: true,
            placeholder: 'Ej. Cunetas obstruidas por basura y estancamiento en calle principal',
          },
        ],
      },
      {
        id: 3,
        title: 'Residuos y contaminación',
        fields: [
          {
            key: 'waste_collection',
            label: 'Recolección de residuos',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'regular', label: 'Recolección municipal regular' },
              { value: 'irregular', label: 'Recolección irregular o parcial' },
              { value: 'sin_servicio', label: 'Sin servicio de recolección' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'waste_disposal',
            label: 'Disposición de basura',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'relleno', label: 'Relleno sanitario autorizado' },
              { value: 'botadero', label: 'Botadero a cielo abierto o quebradas' },
              { value: 'quema', label: 'Quema o entierro en viviendas' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'recycling',
            label: 'Reciclaje',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'acopio', label: 'Separación y acopio comunitario activo' },
              { value: 'aislado', label: 'Iniciativas aisladas o recicladores informales' },
              { value: 'sin_reciclaje', label: 'Sin separación ni reciclaje' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'pollution_sources',
            label: 'Contaminación observada del aire, agua y suelo (selección múltiple)',
            type: 'checkboxes',
            full: true,
            columns: 3,
            options: [
              { value: 'aire_quema', label: 'Aire (quema de basura o humo)' },
              { value: 'agua_vertidos', label: 'Agua (vertidos o desechos en ríos)' },
              { value: 'suelo_basura', label: 'Suelo (acumulación de residuos)' },
              { value: 'agroquimicos_ruido', label: 'Agroquímicos o ruido constante' },
              { value: 'sin_evidencia', label: 'Sin contaminación evidente' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
        ],
      },
      {
        id: 4,
        title: 'Ecosistemas y gestión de riesgos',
        fields: [
          {
            key: 'green_areas',
            label: 'Áreas verdes y biodiversidad',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'conservada', label: 'Cobertura vegetal conservada' },
              { value: 'fragmentada', label: 'Pérdida o fragmentación moderada' },
              { value: 'deforestacion', label: 'Deforestación, tala o erosión severa' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'conservation_efforts',
            label: 'Conservación de recursos naturales',
            type: 'text',
            placeholder: 'Ej. Brigada de reforestación y protección de naciente comunitaria',
          },
          {
            key: 'extreme_events',
            label: 'Inundaciones y sequías (eventos observados)',
            type: 'select',
            placeholder: 'Selecciona una opción',
            options: [
              { value: 'inundaciones', label: 'Inundaciones frecuentes en época de lluvia' },
              { value: 'sequias', label: 'Sequías prolongadas o estrés hídrico' },
              { value: 'ambas', label: 'Inundaciones y sequías estacionales' },
              { value: 'sin_eventos', label: 'Sin eventos extremos recientes' },
              { value: 'desconocido', label: 'Desconocido' },
            ],
          },
          {
            key: 'exposed_homes_count',
            label: 'Viviendas expuestas a amenazas naturales',
            type: 'number',
            placeholder: 'Ej. 45',
            unknown: true,
            unknownLabel: 'Desconocido',
          },
          {
            key: 'potential_hazards',
            label: 'Amenazas naturales y riesgos potenciales (selección múltiple)',
            type: 'checkboxes',
            full: true,
            columns: 2,
            options: [
              { value: 'deslizamientos', label: 'Deslizamientos o derrumbes' },
              { value: 'desbordamiento', label: 'Desbordamiento de ríos o quebradas' },
              { value: 'incendios', label: 'Incendios forestales o de maleza' },
              { value: 'escasez_futura', label: 'Riesgo de agotamiento hídrico' },
              { value: 'desconocido', label: 'No disponible' },
            ],
          },
        ],
      },
      {
        id: 5,
        title: 'Problemas ambientales prioritarios',
        fields: [
          {
            key: 'observed_environmental_impacts',
            label: 'Principales afectaciones ambientales observadas',
            type: 'textarea',
            full: true,
            placeholder: 'Ej. Acumulación de basura en la quebrada y aguas grises en calles sin drenaje.',
          },
          {
            key: 'priority_risks',
            label: 'Riesgos potenciales prioritarios',
            type: 'textarea',
            full: true,
            placeholder: 'Ej. Posible desbordamiento en invierno y contaminación del pozo comunitario.',
          },
          {
            key: 'affected_population_or_ecosystems',
            label: 'Población o ecosistemas afectados',
            type: 'text',
            placeholder: 'Ej. 85 familias de la ribera y bosque de galería',
          },
          {
            key: 'identified_causes',
            label: 'Causas identificadas',
            type: 'text',
            placeholder: 'Ej. Falta de recolección municipal y tala en zona de recarga',
          },
          {
            key: 'intervention_needs',
            label: 'Necesidades de intervención',
            type: 'textarea',
            placeholder: 'Ej. Limpieza de cauce, puntos de acopio y educación ambiental comunitaria.',
          },
          {
            key: 'available_resources',
            label: 'Recursos disponibles',
            type: 'textarea',
            placeholder: 'Ej. Comité ambiental local, vivero escolar y voluntariado juvenil.',
          },
        ],
      },
    ],
  },
}

export function getFormConfig(typeId) {
  return formConfigs[typeId] || formConfigs['desarrollo-humano']
}

// Crea las respuestas vacías con la forma correcta para cada campo.
export function createEmptyAnswers(form) {
  const answers = {}
  form.sections.forEach((section) => {
    section.fields.forEach((field) => {
      if (field.type === 'checkboxes') answers[field.key] = []
      else if (field.unknown) answers[field.key] = { value: '', unknown: false }
      else answers[field.key] = ''
    })
  })
  return answers
}

function fieldHasData(field, value) {
  if (field.type === 'checkboxes') return Array.isArray(value) && value.length > 0
  if (field.unknown) return Boolean(value && (value.unknown || String(value.value || '').trim()))
  return String(value || '').trim().length > 0
}

export function sectionHasData(section, answers) {
  return section.fields.some((field) => fieldHasData(field, answers[field.key]))
}

export function getFormProgress(form, answers) {
  const total = form.sections.length
  const completed = form.sections.filter((section) => sectionHasData(section, answers)).length
  return {
    completed,
    total,
    percent: total === 0 ? 0 : Math.round((completed / total) * 100),
  }
}
