import { configureStore } from '@reduxjs/toolkit';

type FoundationState = Record<string, never>;

export function makeStore() {
  const initialState: FoundationState = {};
  return configureStore({
    reducer: (state: FoundationState = initialState) => state,
    devTools: process.env.NODE_ENV !== 'production',
  });
}

export type AppStore = ReturnType<typeof makeStore>;
export type RootState = ReturnType<AppStore['getState']>;
export type AppDispatch = AppStore['dispatch'];
