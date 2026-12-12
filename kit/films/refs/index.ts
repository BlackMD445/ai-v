// /ai-v's reference sheets: the character library drawn in the kit's own engine (no words, no audio).
import { FilmDef } from '../../types';
import { DURATION, Film } from './film';

export const refs: FilmDef = { id: 'Refs', duration: DURATION, words: [], create: (canvas, o) => Film.create(canvas, o, 'day') };
