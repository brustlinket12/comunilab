// Plan de trabajo de demostración. Los datos son ficticios y se editan en memoria.
export const workPlanTemplate = {
  generatedDate: '12 dic 2026',
  diagnosis: 'Acceso limitado a oportunidades de formación técnica y escasa participación comunitaria.',
  generalObjective: 'Fortalecer las capacidades y oportunidades de desarrollo de la población.',
  specificObjectives: [
    'Mejorar el acceso a capacitación técnica pertinente para jóvenes y personas adultas de la comunidad.',
    'Promover la participación comunitaria activa y la articulación entre organizaciones locales.',
  ],
  activities: [
    {
      id: 'act-1',
      name: 'Identificar las necesidades de capacitación de la población',
      description: 'Mapeo participativo y encuestas breves para priorizar oficios y habilidades técnicas demandadas.',
      owner: 'Coordinación del proyecto',
      startMonth: 1,
      endMonth: 2,
      resources: 'Espacios comunitarios y personal técnico',
      indicator: 'Participantes capacitados',
    },
    {
      id: 'act-2',
      name: 'Organizar talleres de formación técnica',
      description: 'Desarrollo de módulos prácticos de capacitación técnica con acompañamiento en aula y práctica.',
      owner: 'Facilitadores',
      startMonth: 2,
      endMonth: 5,
      resources: 'Materiales educativos, equipos y personal técnico',
      indicator: 'Talleres realizados',
    },
    {
      id: 'act-3',
      name: 'Desarrollar jornadas de participación comunitaria',
      description: 'Asambleas, mesas de trabajo y encuentros vecinales para fortalecer la organización local.',
      owner: 'Organizaciones comunitarias',
      startMonth: 2,
      endMonth: 5,
      resources: 'Espacios comunitarios y materiales educativos',
      indicator: 'Nivel de participación comunitaria',
    },
    {
      id: 'act-4',
      name: 'Evaluar los resultados de las actividades',
      description: 'Sistematización de aprendizajes, medición de indicadores y cierre participativo con la comunidad.',
      owner: 'Coordinación del proyecto',
      startMonth: 5,
      endMonth: 6,
      resources: 'Personal técnico y espacios comunitarios',
      indicator: 'Participantes capacitados',
    },
  ],
  indicators: [
    {
      id: 'ind-1',
      name: 'Participantes capacitados',
      target: '80 personas',
      baseline: 'Línea base: 12 personas',
      verification: 'Listas de asistencia y certificados',
    },
    {
      id: 'ind-2',
      name: 'Talleres realizados',
      target: '12 talleres técnicos',
      baseline: 'Línea base: 0 talleres locales',
      verification: 'Bitácoras de facilitadores',
    },
    {
      id: 'ind-3',
      name: 'Nivel de participación comunitaria',
      target: '75% de asistencia activa',
      baseline: 'Línea base: 30% de asistencia',
      verification: 'Actas de jornadas comunitarias',
    },
  ],
  results: [
    'Mayor acceso a formación técnica para la población joven y adulta de San Miguel.',
    'Fortalecimiento de la organización comunitaria y de la corresponsabilidad vecinal.',
  ],
  risks:
    'Baja disponibilidad horaria de personas trabajadoras durante los talleres y posible saturación de espacios comunitarios en los meses 3 y 4.',
  observations:
    'Se recomienda programar los talleres técnicos en horarios vespertinos o de fin de semana y confirmar los espacios comunitarios con 15 días de anticipación.',
  references: [
    {
      title: 'Diagnóstico participativo ComuniLab',
      detail: 'Fichas de levantamiento de información del sector San Miguel, diciembre de 2026.',
    },
    {
      title: 'Guía metodológica de planificación comunitaria',
      detail: 'Marco de referencia para el diseño de intervenciones basadas en evidencia territorial.',
    },
    {
      title: 'Actas de asamblea y fichas de campo',
      detail: 'Registros de participación y priorización de necesidades levantados con la comunidad.',
    },
    {
      title: 'Marco lógico del proyecto',
      detail: 'Indicadores, metas, medios de verificación y supuestos para el seguimiento semestral.',
    },
  ],
}

export const planOwners = ['Coordinación del proyecto', 'Facilitadores', 'Organizaciones comunitarias']

export function createWorkPlan(projectName = '') {
  const plan = JSON.parse(JSON.stringify(workPlanTemplate))
  if (projectName) plan.title = projectName
  return plan
}
