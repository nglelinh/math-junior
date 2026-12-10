---
layout: thtt_article
title: "Nhân bài hình học kỳ thi vào đại học 1987"
slug: "01-nhan-bai-hinh-hoc-ky-thi-vao-dai-hoc-1987"
section: "Toán học sơ cấp"
author: "Trần Văn Vàng"
issue: 162
month: "7–8"
year: 1988
magazine_pages: "1–2"
lang: vi
permalink: /thtt/162/01-nhan-bai-hinh-hoc-ky-thi-vao-dai-hoc-1987/
---

Trước tiên xin nhắc lại bài số 21, ôn tập chương 1, trong sách hình học lớp 12:

> «Cho $1$ hình chóp $S.ABC$. Trên ba cạnh $SA, SB, SC$ ta lấy ba điểm bất kỳ $A', B', C'$. Chứng minh rằng tỷ số thể tích của $2$ hình chóp $S.A'B'C'$ và $S.ABC$ bằng tỷ số $\dfrac{SA' \cdot SB' \cdot SC'}{SA \cdot SB \cdot SC}$.»

Khi giải bài toán này nhiều bạn vẽ đường cao của $2$ hình chóp đã cho cùng xuất phát từ $S$. Do mặt phẳng $(A'B'C')$ không song song với mặt phẳng $(ABC)$ nên gặp bế tắc ngay từ đầu. Nhưng nếu ta vẽ đường cao của $S.A'B'C'$ xuất phát từ $C'$ và của hình chóp $S.ABC$ xuất phát từ $C$, ký hiệu là $C'H'$ và $CH$ thì ta giải bài toán một cách dễ dàng. Thật vậy, ta thấy $C'H' \parallel CH$ và các điểm $S, H', H$ thẳng hàng ($H'$ và $H$ nằm trong mặt phẳng $(SAB)$).

Do đó:

$$\begin{aligned}
V_{S.A'B'C'} &= \frac{1}{3} \cdot \frac{1}{2} SA' \cdot SB' \sin\alpha \cdot C'H', \\
V_{S.ABC} &= \frac{1}{3} \cdot \frac{1}{2} SA \cdot SB \sin\alpha \cdot CH
\end{aligned}$$

(trong đó $\widehat{ASB} = \alpha$). Vậy:

$$\frac{V_{S.A'B'C'}}{V_{S.ABC}} = \frac{SA' \cdot SB' \cdot C'H'}{SA \cdot SB \cdot CH}.$$

Nhưng vì $\dfrac{C'H'}{CH} = \dfrac{SC'}{SC}$ nên

$$\frac{V_{S.A'B'C'}}{V_{S.ABC}} = \frac{SA' \cdot SB' \cdot SC'}{SA \cdot SB \cdot SC}. \qquad \text{(đ.p.c.m)}$$

Dưới đây chúng ta ứng dụng kết quả của bài toán này để giải bài toán hình học thi vào Đại học và Cao đẳng ở miền Bắc ngày 24-6-1987 (đó chính là phần 2 của câu IV):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/162/figures/fig-01-h1.svg' | relative_url }}" alt="Hình chóp S.ABC với A', B', C' trên các cạnh bên và hai đường cao C'H', CH">
  <figcaption>Hình minh họa bài toán tỷ số thể tích hình chóp $S.A'B'C'$ và $S.ABC$</figcaption>
</figure>

> «Cho một hình chóp tứ giác đều $P.ABCD$, đỉnh $P$. Một mặt phẳng cắt $PA, PB, PC, PD$ tại $M, N, Q, R$ tương ứng *(bản in gốc ghi nhầm là $M, N, P, Q$)*. Đặt $PM = m$, $PQ = q$, $PN = n$, $PR = r$. Chứng minh rằng:
> $$\frac{1}{m} + \frac{1}{q} = \frac{1}{n} + \frac{1}{r}.$$»

Trước hết, ta hãy thử tìm hiểu xem đẳng thức cần chứng minh có gì đặc biệt, và nó tương đương với đẳng thức nào? Ta có:

$$\frac{1}{m} + \frac{1}{q} = \frac{1}{n} + \frac{1}{r} \iff \frac{m + q}{mq} = \frac{n + r}{nr} \iff nr(m + q) = mq(n + r) \iff nrm + nrq = mqn + mqr.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/162/figures/fig-01-h2.svg' | relative_url }}" alt="Hình chóp tứ giác đều P.ABCD và thiết diện MNQR">
  <figcaption>Hình chóp tứ giác đều $P.ABCD$ bị cắt bởi mặt phẳng $(MNQR)$</figcaption>
</figure>

Trong đẳng thức cuối cùng, mỗi số hạng là tích của $3$ độ dài của $3$ cạnh một hình chóp tam giác. Chẳng hạn, hãy thử xét tích $nrm$. Đó chính là tích $3$ cạnh bên $PN, PR, PM$ của hình chóp tam giác $P.NRM$. Từ đó ta suy nghĩ đến việc vận dụng kết quả bài toán 21 như sau:

Vì $P.ABCD$ là hình chóp tứ giác đều nên ta gọi:

$$PA = PB = PC = PD = b, \qquad V_{P.ABD} = V_{P.ABC} = V_{P.ACD} = V_{P.BCD} = V.$$

Khi đó ta có:

$$\frac{V_{P.MNQ}}{V} = \frac{mnq}{b^3} \iff V_{P.MNQ} = \frac{mnqV}{b^3}.$$

Hoàn toàn tương tự ta có:

$$V_{P.NQR} = \frac{nqrV}{b^3}, \qquad V_{P.QRM} = \frac{qrmV}{b^3}, \qquad V_{P.RMN} = \frac{rmnV}{b^3}.$$

Do đó, vì $V_{P.MNQ} + V_{P.QRM} = V_{P.MNR} + V_{P.NQR}$ nên ta có:

$$\begin{aligned}
\frac{mnqV}{b^3} + \frac{qrmV}{b^3} &= \frac{rmnV}{b^3} + \frac{nqrV}{b^3} \\
\implies mnq + qrm &= mnr + nqr \\
\implies mq(n + r) &= nr(m + q) \\
\implies \frac{m + q}{mq} &= \frac{n + r}{nr} \\
\implies \frac{1}{m} + \frac{1}{q} &= \frac{1}{n} + \frac{1}{r}. \qquad \text{(đpcm)}
\end{aligned}$$

Các bạn thấy đấy: thật là đơn giản. Ấy vậy mà trong kỳ thi năm đó có rất nhiều bạn thí sinh không giải được câu này!
