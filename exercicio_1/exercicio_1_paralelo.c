/*
 * Contagem de linhas e palavras em vários arquivos — versão paralela com OpenMP.
 *
 * Equivalente ao script Python com asyncio/aiofiles:
 *   - lista os arquivos regulares da pasta e ordena pelo nome
 *   - para cada arquivo conta linhas ('\n') e palavras (sequências separadas
 *     por espaço em branco, como str.split() sem argumentos)
 *   - mede apenas o tempo do processamento dos arquivos
 *
 * Diferença em relação ao Python: cada arquivo é lido em blocos de 1 MiB,
 * então a memória por thread é O(1) em vez de O(tamanho do arquivo).
 *
 * Compilar:  gcc -O2 -fopenmp -o programa programa.c
 * Executar:  OMP_NUM_THREADS=4 ./programa [pasta]
 *            (pasta padrão: /dados/arquivos)
 */
#define _DEFAULT_SOURCE
#include <dirent.h>
#include <omp.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>

#define PASTA_PADRAO "/home/wrignic01/Área de trabalho/TPS_LEO_PB/textos"
// #define PASTA_PADRAO "/dados/arquivos"
#define TAM_BLOCO (1 << 20) /* 1 MiB */

typedef struct {
    char *nome;
    char *caminho;
    long linhas;
    long palavras;
    int erro;
} Resultado;

/* Mesmo conjunto de espaços em branco ASCII que str.split() reconhece. */
static inline int eh_espaco(unsigned char c) {
    return c == ' ' || (c >= '\t' && c <= '\r') || (c >= 0x1c && c <= 0x1f);
}

/* Conta linhas e palavras lendo o arquivo em blocos. Retorna 0 se ok. */
static int contar(const char *caminho, long *linhas, long *palavras) {
    FILE *f = fopen(caminho, "rb");
    if (!f) return -1;

    unsigned char *buf = malloc(TAM_BLOCO);
    if (!buf) { fclose(f); return -1; }

    long l = 0, p = 0;
    int dentro_palavra = 0; /* estado preservado entre blocos */
    size_t n;

    while ((n = fread(buf, 1, TAM_BLOCO, f)) > 0) {
        for (size_t i = 0; i < n; i++) {
            unsigned char c = buf[i];
            if (c == '\n') l++;
            if (eh_espaco(c)) {
                dentro_palavra = 0;
            } else if (!dentro_palavra) {
                dentro_palavra = 1;
                p++;
            }
        }
    }

    int falhou = ferror(f);
    free(buf);
    fclose(f);
    if (falhou) return -1;

    *linhas = l;
    *palavras = p;
    return 0;
}

static int cmp_nome(const void *a, const void *b) {
    const Resultado *ra = a, *rb = b;
    return strcmp(ra->nome, rb->nome);
}

/* Lista os arquivos regulares da pasta (equivalente a p.is_file()). */
static Resultado *listar_arquivos(const char *pasta, int *qtd) {
    DIR *d = opendir(pasta);
    if (!d) { perror(pasta); return NULL; }

    int cap = 64, n = 0;
    Resultado *v = malloc(cap * sizeof *v);
    struct dirent *e;

    while ((e = readdir(d)) != NULL) {
        if (strcmp(e->d_name, ".") == 0 || strcmp(e->d_name, "..") == 0)
            continue;

        size_t tam = strlen(pasta) + 1 + strlen(e->d_name) + 1;
        char *caminho = malloc(tam);
        snprintf(caminho, tam, "%s/%s", pasta, e->d_name);

        struct stat st;
        if (stat(caminho, &st) != 0 || !S_ISREG(st.st_mode)) {
            free(caminho);
            continue;
        }

        if (n == cap) {
            cap *= 2;
            v = realloc(v, cap * sizeof *v);
        }
        v[n].nome = strdup(e->d_name);
        v[n].caminho = caminho;
        v[n].linhas = v[n].palavras = 0;
        v[n].erro = 0;
        n++;
    }
    closedir(d);

    qsort(v, n, sizeof *v, cmp_nome); /* sorted(...) do Python */
    *qtd = n;
    return v;
}

int main(int argc, char **argv) {
    const char *pasta = argc > 1 ? argv[1] : PASTA_PADRAO;

    int n;
    Resultado *arq = listar_arquivos(pasta, &n);
    if (!arq) return 1;

    double inicio = omp_get_wtime();

    /*
     * Cada iteração processa um arquivo inteiro e escreve só na sua própria
     * posição do vetor, então não há condição de corrida.
     * schedule(dynamic): arquivos têm tamanhos diferentes; a thread que
     * termina primeiro pega o próximo arquivo, equilibrando a carga.
     */
    #pragma omp parallel for schedule(dynamic, 1)
    for (int i = 0; i < n; i++) {
        arq[i].erro = contar(arq[i].caminho, &arq[i].linhas, &arq[i].palavras);
    }

    double tempo_total = omp_get_wtime() - inicio;

    for (int i = 0; i < n; i++) {
        if (arq[i].erro)
            printf("%s\nErro ao ler o arquivo\n\n", arq[i].nome);
        else
            printf("%s\nLinhas: %ld\nPalavras: %ld\n\n",
                   arq[i].nome, arq[i].linhas, arq[i].palavras);
    }

    printf("Threads: %d\n", omp_get_max_threads());
    printf("Tempo total: %.6fs\n", tempo_total);

    for (int i = 0; i < n; i++) {
        free(arq[i].nome);
        free(arq[i].caminho);
    }
    free(arq);
    return 0;
}