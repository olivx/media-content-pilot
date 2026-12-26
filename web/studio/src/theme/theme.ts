import { createTheme } from "@mui/material";
import { colors } from "./colors";

export const studioTheme = createTheme({
  palette: {
    primary: { main: colors.primary },
    text: { primary: colors.text },
    background: { default: colors.canvas },
  },
  shape: { borderRadius: 10 },
  typography: {
    fontFamily: 'Inter, "Segoe UI", Arial, sans-serif',
    button: { textTransform: "none", fontWeight: 600 },
  },
  components: {
    MuiCssBaseline: {
      styleOverrides: {
        ":root": Object.fromEntries(
          Object.entries(colors).map(([name, value]) => [`--${name}`, value]),
        ),
      },
    },
    MuiButton: { defaultProps: { disableElevation: true } },
    MuiTextField: { defaultProps: { size: "small", fullWidth: true } },
  },
});
