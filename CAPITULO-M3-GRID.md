# Módulo 3 — CSS Grid e Design System

**APW 2026 — 2º Trimestre**

---

## Aula 1 — Fundamentos do CSS Grid

### Grid vs Flexbox

| | Flexbox | Grid |
|--|---------|------|
| Dimensões | 1D (linha OU coluna) | 2D (linha E coluna) |
| Uso ideal | Componentes (navbar, cards) | Layouts de página |
| Controle | Pelo container | Pelo container e pelo item |

### Conceitos básicos

```css
.container {
    display: grid;

    /* Colunas */
    grid-template-columns: 200px 1fr 1fr;
    /* 3 colunas: 200px fixo + 2 iguais */

    /* Linhas */
    grid-template-rows: auto 1fr auto;
    /* 3 linhas: auto + flexível + auto */

    /* Espaço entre células */
    gap: 1rem;
    gap: 1rem 2rem; /* row-gap column-gap */
}
```

### A unidade `fr` (fração)

```css
/* 3 colunas iguais */
grid-template-columns: 1fr 1fr 1fr;
/* equivale a: */
grid-template-columns: repeat(3, 1fr);

/* Proporção 2:1:1 */
grid-template-columns: 2fr 1fr 1fr;

/* Misturar px e fr */
grid-template-columns: 250px 1fr; /* sidebar + conteúdo */
```

---

## Aula 2 — grid-template-areas e Posicionamento

### grid-template-areas

```css
.pagina {
    display: grid;
    grid-template-areas:
        "header header header"
        "nav    main   sidebar"
        "footer footer footer";
    grid-template-columns: 200px 1fr 200px;
    grid-template-rows: 60px 1fr 50px;
    min-height: 100vh;
}

/* Cada filho recebe seu nome de área */
header { grid-area: header; }
nav    { grid-area: nav; }
main   { grid-area: main; }
aside  { grid-area: sidebar; }
footer { grid-area: footer; }
```

### grid-column e grid-row

```css
/* Ocupa da linha 1 até 3 (span 2) */
.destaque {
    grid-column: 1 / span 2;
    grid-row: 1 / span 2;
}

/* Ocupa toda a largura */
.banner { grid-column: 1 / -1; }
```

---

## Aula 3 — Galeria Responsiva e Design System

### auto-fit + minmax (responsivo sem @media!)

```css
.galeria {
    display: grid;
    /* "Coloque quantas colunas couberem, cada uma com min 200px" */
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 1.5rem;
}
/* Resultado: 1 coluna no mobile, 2-3-4 no desktop automaticamente! */
```

### Design System completo

```css
:root {
    /* Paleta de cores */
    --cor-primaria:      #1e40af;
    --cor-primaria-dark: #1d3480;
    --cor-secundaria:    #16a34a;
    --cor-texto:         #1f2937;
    --cor-fundo:         #f8fafc;
    --cor-borda:         #e2e8f0;

    /* Tipografia */
    --fonte:     'Inter', system-ui, sans-serif;
    --texto-sm:  0.875rem;
    --texto-base: 1rem;
    --texto-lg:  1.125rem;
    --texto-xl:  1.25rem;

    /* Espaçamento (escala 4pt) */
    --esp-1: 0.25rem;
    --esp-2: 0.5rem;
    --esp-4: 1rem;
    --esp-6: 1.5rem;
    --esp-8: 2rem;

    /* Bordas */
    --raio-sm: 4px;
    --raio-md: 8px;
    --raio-lg: 16px;
    --raio-full: 9999px;
}
```

---

## Aula 4 — Grid Responsivo e Boas Práticas

```css
/* Mobile first */
.layout {
    display: grid;
    grid-template-columns: 1fr;
    grid-template-areas:
        "header"
        "main"
        "sidebar"
        "footer";
}

/* Desktop */
@media (min-width: 1024px) {
    .layout {
        grid-template-columns: 1fr 300px;
        grid-template-areas:
            "header  header"
            "main    sidebar"
            "footer  footer";
    }
}
```

### Grid + Flexbox juntos

> 💡 **Regra:** Use **Grid** para o layout da página, **Flexbox** para os componentes internos.

```css
/* Grid para a página */
.app { display: grid; grid-template-rows: auto 1fr auto; }

/* Flexbox para a navbar (componente) */
.navbar { display: flex; justify-content: space-between; align-items: center; }

/* Grid para os cards */
.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); }
```
