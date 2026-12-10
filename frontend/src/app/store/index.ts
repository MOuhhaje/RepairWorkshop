import { configureStore } from '@reduxjs/toolkit';
import { useDispatch, useSelector } from 'react-redux';

// No domain state until Identity and the subsequent approved lots.
type FoundationState = Record<string, never>;
const initialState: FoundationState = {};

export const store = configureStore({
  reducer: (state: FoundationState = initialState) => state,
  devTools: import.meta.env.DEV,
});

export type RootState = ReturnType<typeof store.getState>;
export type AppDispatch = typeof store.dispatch;
export const useAppDispatch = useDispatch.withTypes<AppDispatch>();
export const useAppSelector = useSelector.withTypes<RootState>();
