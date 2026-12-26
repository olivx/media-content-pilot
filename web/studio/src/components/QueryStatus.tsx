import { Alert, Button, CircularProgress } from "@mui/material";

type QueryStatusProps = {
  error: Error | null;
  retry: () => void;
  loading: boolean;
};

export function QueryStatus({ error, retry, loading }: QueryStatusProps) {
  if (error) {
    return (
      <Alert severity="error" action={<Button onClick={retry}>Retry</Button>}>
        {error.message}
      </Alert>
    );
  }
  return loading ? (
    <CircularProgress size={24} aria-label="Loading studio" />
  ) : null;
}
