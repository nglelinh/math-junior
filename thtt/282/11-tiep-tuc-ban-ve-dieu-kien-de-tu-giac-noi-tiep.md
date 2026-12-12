---
layout: thtt_article
title: "Tiếp tục bàn về điều kiện để tứ giác nội tiếp"
slug: "11-tiep-tuc-ban-ve-dieu-kien-de-tu-giac-noi-tiep"
section: "Diễn đàn dạy và học toán"
author: "Nguyễn Đức Tấn (Tp Hồ Chí Minh)"
issue: 282
month: "12"
year: 2000
magazine_pages: "21"
pages: "21"
lang: vi
permalink: /thtt/282/11-tiep-tuc-ban-ve-dieu-kien-de-tu-giac-noi-tiep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/282/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy và học toán">
</figure>

Trên tạp chí THTT số 252 (6/1998) và số 268 (10/1999) thầy giáo Lê Quốc Hán đã nêu $10$ khẳng định tương đương về tứ giác nội tiếp. Khẳng định số $6$ cũng đã được chứng minh trong THTT số 258 (12/1998).

Bài này góp thêm một tiêu chuẩn nữa để tứ giác nội tiếp được.

**Bài toán.** Về phía ngoài một tứ giác lồi $ABCD$ vẽ các hình bình hành sao cho mỗi hình bình hành có một cạnh là cạnh của tứ giác và có cạnh kề với nó bằng cạnh đối của cạnh nói trên của tứ giác và hai hình bình hành có chung đỉnh thì hai góc của chúng tại đỉnh đó bù nhau.

Chứng minh rằng tứ giác $ABCD$ nội tiếp một đường tròn khi và chỉ khi tứ giác có các đỉnh là tâm của bốn hình bình hành nói trên cũng là hình bình hành.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/282/figures/fig-tu-giac-noi-tiep.svg' | relative_url }}" alt="Hình vẽ điều kiện để tứ giác nội tiếp">
</figure>

**Lời giải.** Ta kí hiệu như trên hình vẽ.

Từ giả thiết dễ dàng chứng minh được:
$$\triangle ABE = \triangle FDC\ (\text{c-g-c}) \implies AN = CQ \quad \text{và} \quad \widehat{NAB} = \widehat{DFC} = \widehat{QCG}.$$
Tương tự ta có: $AM = CP$, $BN = DQ$, $BP = DM$ và $\widehat{MAD} = \widehat{PCJ}$, $\widehat{QDC} = \widehat{NBE}$, $\widehat{MDA} = \widehat{PBK}$ $(*)$.

Từ $(*)$ chứng minh được: Tứ giác $ABCD$ nội tiếp
$$\begin{aligned}
&\iff \begin{cases} \widehat{DAB} + \widehat{DCB} = 180^\circ \\ \widehat{ABC} + \widehat{ADC} = 180^\circ \end{cases} \\
&\iff \begin{cases} \widehat{DAB} = \widehat{QCJ} \\ \widehat{EBK} = \widehat{ADC} \end{cases} \iff \begin{cases} \widehat{MAN} = \widehat{PCQ} \\ \widehat{NBP} = \widehat{QDM} \end{cases} \\
&\iff \begin{cases} \triangle MAN = \triangle PCQ \\ \triangle NBP = \triangle QDM \end{cases} \iff \begin{cases} MN = PQ \\ NP = QM \end{cases} \\
&\iff MNPQ \text{ là hình bình hành.}
\end{aligned}$$

*Chú ý:* Kết luận vẫn đúng khi $M, A, N$ hoặc $N, B, P$ thẳng hàng.
