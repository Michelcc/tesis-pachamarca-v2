export type DiaPronostico = {
  fecha: string;
  temp_min_c: number;
  temp_max_c: number;
  prob_precipitacion: number;
  descripcion: string;
};

export type PronosticoResponse = {
  fuente: string;
  lat: number;
  lng: number;
  dias: DiaPronostico[];
};

export type TopCultivo = {
  rank: number;
  cultivo: string;
  probabilidad: number;
};

export type PrediccionCultivoResponse = {
  modelo: string;
  top3: TopCultivo[];
};

export type Parcela = {
  id: number;
  nombre: string;
  lat: number;
  lng: number;
  altitud_msnm: number | null;
  cultivo_actual: string | null;
  pendiente_sincronizar: number;
  created_at: number;
};

export type Producto = {
  id: number;
  nombre: string;
  categoria: string;
  precio: number;
  unidad: string;
  stock: number;
  disponible: number;
  created_at: number;
};
