// Tipos de intervención y datos de ejemplo. Los proyectos reales llegan desde la API.
export const interventionTypes = [
  {
    id: 'desarrollo-humano',
    title: 'Desarrollo humano',
    fullTitle: 'Desarrollo Humano y Social',
    subtitle: 'Educación, salud, bienestar e inclusión social.',
    description:
      'Para intervenciones orientadas a mejorar las condiciones de vida, capacidades, oportunidades y bienestar de las personas.',
    icon: 'people',
    route: 'desarrollo-humano',
  },
  {
    id: 'desarrollo-comunitario',
    title: 'Desarrollo comunitario',
    fullTitle: 'Desarrollo Comunitario y Territorial',
    subtitle: 'Participación, organización y fortalecimiento territorial.',
    description:
      'Para iniciativas que buscan mejorar la organización comunitaria, la participación ciudadana, la convivencia y las capacidades colectivas.',
    icon: 'network',
    route: 'desarrollo-comunitario',
  },
  {
    id: 'desarrollo-economico',
    title: 'Desarrollo económico y productivo',
    fullTitle: 'Desarrollo Económico y Productivo',
    subtitle: 'Empleo, emprendimiento y generación de ingresos.',
    description:
      'Para proyectos enfocados en mejorar las oportunidades económicas, desarrollar capacidades productivas, promover emprendimientos y fortalecer la inserción laboral.',
    icon: 'briefcase',
    route: 'desarrollo-economico',
  },
  {
    id: 'medio-ambiente-habitat',
    title: 'Medio ambiente y hábitat',
    fullTitle: 'Medio Ambiente y Hábitat',
    subtitle: 'Sostenibilidad, infraestructura y condiciones del entorno.',
    description:
      'Para intervenciones relacionadas con conservación ambiental, saneamiento, vivienda, servicios básicos, infraestructura comunitaria y gestión de riesgos.',
    icon: 'home',
    route: 'medio-ambiente',
  },
]

export const BASE_PROJECTS = [
  {
    id: 'residuos-rio-claro',
    name: 'Gestión de residuos y puntos verdes',
    location: 'Sector Río Claro',
    status: 'NUEVO',
    typeId: 'medio-ambiente-habitat',
    createdAt: '2026-12-02',
    createdLabel: '02 Dic',
    updatedAt: '2026-12-09',
    updatedLabel: '09 Dic',
    completedFields: 2,
    totalFields: 5,
    summary: 'Levantamiento ambiental en curso para identificar puntos críticos de residuos y habilitar puntos verdes comunitarios.',
  },
  {
    id: 'san-miguel',
    name: 'Fortalecimiento del desarrollo comunitario de San Miguel',
    location: 'Cantón San Miguel',
    status: 'CON PLAN',
    typeId: 'desarrollo-comunitario',
    createdAt: '2026-11-15',
    createdLabel: '15 Nov',
    updatedAt: '2026-12-12',
    updatedLabel: '12 Dic',
    completedFields: 5,
    totalFields: 5,
    summary: 'Plan de trabajo estructurado para fortalecer capacidades, participación y organización comunitaria en San Miguel.',
  },
  {
    id: 'tutorias-esperanza',
    name: 'Tutorías escolares y refuerzo lector',
    location: 'Centro Comunal La Esperanza',
    status: 'CON PLAN',
    typeId: 'desarrollo-humano',
    createdAt: '2026-10-28',
    createdLabel: '28 Oct',
    updatedAt: '2026-12-08',
    updatedLabel: '08 Dic',
    completedFields: 5,
    totalFields: 5,
    summary: 'Intervención de refuerzo escolar y acompañamiento lector para niñez y adolescencia del centro comunal.',
  },
  {
    id: 'agua-norte',
    name: 'Red de agua segura y filtros comunitarios',
    location: 'Vereda El Salitre',
    status: 'CON PLAN',
    typeId: 'medio-ambiente-habitat',
    createdAt: '2026-10-12',
    createdLabel: '12 Oct',
    updatedAt: '2026-12-04',
    updatedLabel: '04 Dic',
    completedFields: 5,
    totalFields: 5,
    summary: 'Plan para ampliar el acceso a agua segura mediante filtros comunitarios y mantenimiento de la red local.',
  },
]

export function getInterventionType(typeId) {
  return interventionTypes.find((type) => type.id === typeId) || interventionTypes[0]
}

export function getProjectStatusVariant(status) {
  if (status === 'CON PLAN') return 'success'
  if (status === 'NUEVO') return 'new'
  return 'warning'
}

export function formatDateLong(isoDate) {
  const date = new Date(`${isoDate}T12:00:00`)
  return new Intl.DateTimeFormat('es-EC', { day: '2-digit', month: 'short', year: 'numeric' }).format(date)
}

function formatDateShort(isoDate) {
  const date = new Date(`${isoDate}T12:00:00`)
  return new Intl.DateTimeFormat('es-EC', { day: '2-digit', month: 'short' }).format(date)
}

// Convierte un proyecto de la API a la forma que usan las pantallas.
export function mapApiProject(apiProject) {
  const createdAt = (apiProject.created_at || new Date().toISOString()).slice(0, 10)
  const typeId = apiProject.type_id || 'desarrollo-comunitario'

  return {
    id: String(apiProject.id),
    name: apiProject.name,
    location: 'Por definir',
    status: 'NUEVO',
    typeId,
    createdAt,
    createdLabel: formatDateShort(createdAt),
    updatedAt: createdAt,
    updatedLabel: formatDateShort(createdAt),
    completedFields: 0,
    totalFields: 5,
    summary:
      apiProject.description ||
      `Expediente inicial para una intervención de ${getInterventionType(typeId).title.toLowerCase()}.`,
  }
}
