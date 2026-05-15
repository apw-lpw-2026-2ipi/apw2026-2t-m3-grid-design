# PROJETO-M3 — Portal do IFES Aracruz

## Contexto do cliente

**Empresa:** IFES — Instituto Federal do Espírito Santo, Campus Aracruz  
**Localização:** Rodovia ES 010, s/nº — Guaxindiba, Aracruz-ES  
**Contato:** Prof. Carlos Mendes, Coordenador de Cursos Técnicos  

---

## Briefing (em primeira pessoa do cliente)

*"Sou o Prof. Carlos Mendes, coordenador dos cursos técnicos do IFES Aracruz. Precisamos renovar nosso portal de cursos — o atual está desatualizado e não funciona em celular.*

*Quero um portal com: header com o logo do IFES e navegação, uma sidebar com a lista dos cursos técnicos que oferecemos, uma área principal com cards das disciplinas de cada curso (3 colunas no desktop), uma seção de notícias no estilo 'revista' com uma notícia destaque grande e 3 notícias menores ao lado, e um rodapé com links úteis em 4 colunas.*

*O mais importante para mim: que funcione bem no celular, porque muitos alunos em potencial pesquisam pelo celular. Cores do IFES: verde e branco."*

---

## Requisitos funcionais

- [ ] **Header:** logo IFES + navegação horizontal
- [ ] **Sidebar:** lista de cursos técnicos (pelo menos 4)
- [ ] **Grade de disciplinas:** 3 colunas no desktop, 1 no mobile
- [ ] **Seção notícias:** destaque grande (2 colunas) + 3 notícias normais
- [ ] **Footer:** 4 colunas com links por categoria
- [ ] **Responsivo:** funciona em celular (1 coluna)

---

## Restrições técnicas do M3

- ✅ **CSS Grid obrigatório** para o layout principal
- ✅ `grid-template-areas` para layout macro
- ✅ `grid-template-columns` com `fr` e `minmax()`
- ✅ `grid-column: span` para a notícia destaque
- ✅ **Flexbox** permitido para componentes internos (navbar, cards)
- ✅ Design System completo no `:root`
- ✅ Mobile-first com `@media (min-width: ...)`

---

## Entregas por aula

| Aula | Entrega | Commit |
|------|---------|--------|
| 1 | HTML estruturado + layout grid-template-areas | `feat(m3): estrutura html e grid areas` |
| 2 | Grade de disciplinas + sidebar | `feat(m3): grade disciplinas e sidebar` |
| 3 | Seção notícias magazine + footer | `feat(m3): secao noticias e footer grid` |
| 4 | Design system + responsividade mobile | `feat(m3): design system e responsividade` |

---

## Estrutura de arquivos

```
(raiz do repositório)
├── index.html
└── estilo.css
```

---

## Rubrica (100 pontos)

| Critério | Pontos |
|----------|--------|
| `grid-template-areas` no layout principal | 15 |
| Grade de disciplinas com `fr` | 15 |
| Seção notícias com `grid-column: span` | 15 |
| Footer em 4 colunas | 10 |
| Design System no `:root` (5+ variáveis) | 10 |
| Flexbox nos componentes internos | 10 |
| Responsividade mobile | 15 |
| Git: 4+ commits descritivos | 10 |
