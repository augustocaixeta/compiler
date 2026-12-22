# Compilador Pawn, versão mais rápida

<img src=".github/flags/us.svg" height="14" alt="US"> [English](readme.md) | <img src=".github/flags/br.svg" height="14" alt="BR"> **Português**

> [!IMPORTANT]
> Esta é uma **versão modificada** do compilador Pawn do open.mp, não a oficial.
> O compilador oficial fica em [openmultiplayer/compiler][official]. Não leve
> para lá os problemas desta versão.

Ela gera o mesmo `.amx` da 3.10.11 oficial em muito menos tempo.

| Script                               | Oficial 3.10.11 | Esta versão |
| ------------------------------------ | --------------- | ----------- |
| Gamemode grande, 2,7 MB de código    | 7,5 a 7,7 s     | 0,8 s       |
| `y_hooks`, `y_timers`, `y_iterate`   | 1,6 s           | 0,56 s      |
| Script pequeno com `open.mp`         | 0,13 s          | 0,04 s      |

As duas rodaram no mesmo computador, com Windows. Quanto maior o script, maior a
diferença.

## Correções

- O compilador podia fechar com erro no fim da compilação, e mostrar uma
  estimativa de pilha errada, quando um operador era definido depois de ser usado
  ([pawn-lang #259][259]).
- Uma macro que crescia além do tamanho da linha travava o compilador para
  sempre. Agora ele para com o erro 075.
- Dois nomes diferentes podiam ser confundidos e dar o erro 021.
- Uma aspa esquecida podia travar o compilador. Essa foi corrigida por
  [@novusr][novusr] no código oficial, mas ainda não saiu em um release de lá.

## Como foi testado

Foram 1427 compilações no Windows com as mesmas mensagens e o mesmo `.amx` da
3.10.11 oficial, byte a byte. A cada push o workflow também compara os scripts de
teste do projeto com o release oficial, no Windows e no Linux.

## Instalação

1. Baixe o pacote do seu sistema em [Releases][here].
2. Guarde uma cópia dos arquivos `pawncc` e `pawnc` que você usa hoje.
3. Coloque os novos no lugar. Em um servidor open.mp é a pasta `qawno`, onde
   `pawncc.exe` e `pawnc.dll` ficam juntos.

As opções e os includes continuam os mesmos. Para voltar atrás, restaure a sua
cópia. A primeira linha da saída mostra `3.10.11-claudio`, assim dá para saber
qual dos dois está em uso.

## Créditos e licença

O compilador é obra da ITB CompuPhase, de Zeex, Y-Less, Southclaws, da equipe do
open.mp e de todos os [contribuidores][contributors]. A licença é a original, em
[license.txt](license.txt). O readme do projeto oficial, em inglês, continua no
fim do [readme.md](readme.md).

[official]: https://github.com/openmultiplayer/compiler
[contributors]: https://github.com/openmultiplayer/compiler/graphs/contributors
[here]: https://github.com/augustocaixeta/compiler/releases
[259]: https://github.com/pawn-lang/compiler/issues/259
[novusr]: https://github.com/novusr
