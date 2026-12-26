import { CssBaseline, ThemeProvider } from "@mui/material";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { StudioHeader } from "./components/StudioHeader";
import { Studio } from "./Studio";
import { studioTheme } from "./theme/theme";
import "./studio.css";

const queryClient = new QueryClient({
  defaultOptions: { queries: { retry: false } },
});

export function App() {
  return (
    <ThemeProvider theme={studioTheme}>
      <CssBaseline />
      <QueryClientProvider client={queryClient}>
        <StudioHeader />
        <Studio />
      </QueryClientProvider>
    </ThemeProvider>
  );
}
