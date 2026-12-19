# Hasan Zaibak

**Senior Software Engineer & Tech Lead** · São Paulo, Brazil · [Portfolio](https://hasanzaibak.pages.dev/) · [LinkedIn](https://www.linkedin.com/in/alzaibak/)

I like turning a workflow that lives in a spreadsheet into a system people can rely on. At Shopee, that meant building a platform that processed millions of deals a day, from bulk uploads through validation and publication.

Today I lead a product engineering team and still write code across the stack. I work mostly with **TypeScript, React, Node.js, Python and PostgreSQL**.

## [jzpack](https://github.com/hasanzaibak/jzpack) · How much is a smaller archive worth?

I built a Python library that groups JSON records by schema, encodes each column, and compresses the result with Zstandard. One design constraint I care about is keeping a missing field distinct from an explicit `null`.

[![jzpack 0.5.7 benchmark on 623 USGS earthquake records. Level 1 produced 49,158 bytes in 3.177 ms, level 3 produced 46,419 bytes in 3.272 ms, and level 9 produced 42,629 bytes in 4.600 ms. Times are median encode times.](earthquakes.png)](https://github.com/hasanzaibak/jzpack/blob/main/BENCHMARKS.md#eleventh-wave-held-out-realistic-compression-level-frontier)

On this dataset, moving from level 3 to 9 saved **3,790 bytes** and took **41% longer** to encode. I'd use level 3 for frequent writes and test level 9 for archives that get stored once and downloaded many times.

[Source](https://github.com/hasanzaibak/jzpack/tree/main/jzpack) · [Format specification](https://github.com/hasanzaibak/jzpack/blob/main/FORMAT.md) · [Benchmark methodology](https://github.com/hasanzaibak/jzpack/blob/main/BENCHMARKS.md#eleventh-wave-held-out-realistic-compression-level-frontier) · [Raw measurements](https://github.com/hasanzaibak/jzpack/blob/main/benchmarks/results/compression-level-heldout-realistic-20261005.json)

## Elsewhere

I wrote about [structuring Python projects and handling errors](https://www.linkedin.com/pulse/writing-maintainable-python-code-structure-errors-hasan-zaibak-ubjdf/). Outside engineering, I read and write about philosophy.
