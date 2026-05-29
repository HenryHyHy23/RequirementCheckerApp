import { useCallback, useEffect, useState } from 'react'

interface AsyncDataState<T> {
  data: T | null
  error: string | null
  isLoading: boolean
}

export function useAsyncData<T>(
  loader: () => Promise<T>,
  deps: ReadonlyArray<unknown> = [],
) {
  const [state, setState] = useState<AsyncDataState<T>>({
    data: null,
    error: null,
    isLoading: true,
  })

  const reload = useCallback(async () => {
    setState((current) => ({ ...current, isLoading: true, error: null }))

    try {
      const data = await loader()
      setState({ data, error: null, isLoading: false })
    } catch (error) {
      const message = error instanceof Error ? error.message : 'Unknown error'
      setState({ data: null, error: message, isLoading: false })
    }
  }, [loader])

  useEffect(() => {
    void reload()
  }, [reload, ...deps])

  return {
    ...state,
    reload,
  }
}
