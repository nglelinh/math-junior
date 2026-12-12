---
layout: thtt_article
title: "Đường thẳng Simson mở rộng"
slug: "04-duong-thang-simson-mo-rong"
section: "Bạn đọc tìm tòi"
author: "Phạm Thịnh (GV trường THPT Song ngữ Vũng Tàu, Bà Rịa - Vũng Tàu)"
issue: 381
month: "03"
year: 2009
magazine_pages: "5, 15"
pages: "5, 15"
lang: vi
permalink: /thtt/381/04-duong-thang-simson-mo-rong/
---

Trước hết chúng ta nhắc lại một kết quả đẹp trong hình học phẳng:

### Bài toán 1 (Đường thẳng Simson)

*Gọi $Q, H, K$ theo thứ tự là chân các đường vuông góc hạ từ điểm $P$ trên đường tròn ngoại tiếp tam giác $ABC$ đến các cạnh $AB, AC, BC$. Khi đó ba điểm $Q, H, K$ thẳng hàng.*

Lời giải bài toán này đã có trong nhiều tài liệu. Tuy nhiên với kết cấu hoàn mĩ của các yếu tố hình học trong đó đã kích thích chúng tôi tìm đến cội nguồn của các mối liên kết đó. Xin giới thiệu cùng bạn đọc.

### Bài toán 2

*Giả sử điểm $P$ nằm ngoài tam giác $ABC$, nhưng không nằm trong phần góc đối đỉnh của các góc $A, B, C$ của tam giác đó. Các điểm $Q, H, K$ theo thứ tự nằm trên các đường thẳng $AB, AC, BC$ sao cho mỗi bộ bốn điểm $(P, Q, A, H)$; $(P, H, K, C)$; $(P, Q, B, K)$ nằm trên một đường tròn. Khi đó*

$$\widehat{ABC} + \widehat{APC} = \widehat{QHP} + \widehat{PHK}.$$

**Lời giải.** (Hình 1). Từ giả thiết ta có $\widehat{QHP} = \widehat{QAP}$, nên $\widehat{QHP} = 180^\circ - \widehat{BAP}$ và $\widehat{PHK} = 180^\circ - \widehat{PCB}$. Suy ra

$$\widehat{ABC} + \widehat{APC} = \widehat{QHP} + \widehat{PHK}$$

(tổng các góc trong của tứ giác $ABCP$ bằng $360^\circ$) (đpcm).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/381/figures/04-hinh-1.svg' | relative_url }}" alt="Hình 1 — Đường thẳng Simson mở rộng trong tam giác ABC">
  <figcaption>Hình 1</figcaption>
</figure>

**Nhận xét.**

- Từ kết quả Bài toán 2 ta thấy khi $P$ nằm trên cung $AC$ không chứa $B$ của đường tròn $(O)$ ngoại tiếp $\triangle ABC$ thì do $\widehat{ABC} + \widehat{APC} = 180^\circ$ nên $\widehat{QHP} + \widehat{PHK} = 180^\circ$. Từ đó ba điểm $Q, K, H$ thẳng hàng. Ta gọi đường thẳng đi qua $Q, K, H$ này là *đường thẳng Simson mở rộng* của tam giác $ABC$ ứng với điểm $P$ và góc $\widehat{PQA}$.
- Ta có **mệnh đề đảo của Bài toán 2**: *Từ một điểm $P$ nằm ngoài $\triangle ABC$ nhưng không nằm trong phần góc đối đỉnh của các góc $A, B, C$, ta kẻ các tia theo thứ tự cắt $AB, BC, CA$ tại $Q, K, H$ sao cho mỗi bộ bốn điểm $(P, Q, A, H)$; $(P, H, K, C)$; $(P, Q, B, K)$ cùng nằm trên một đường tròn. Nếu $Q, H, K$ thẳng hàng thì $P$ nằm trên đường tròn ngoại tiếp tam giác $ABC$.*

Tiếp tục khai thác tính chất đường thẳng Simson mở rộng vào tứ giác nội tiếp, chúng tôi thu được một kết quả khá đẹp sau đây.

### Bài toán 3

*Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$. Từ một điểm $M$ ta vẽ sáu đường thẳng theo thứ tự cắt các đường thẳng $AB, BC, CD, DA, AC, BD$ tại $P, Q, R, H, K, T$ sao cho mỗi bộ năm điểm $(M, A, H, P, K)$; $(M, B, P, T, Q)$; $(M, C, R, K, Q)$; $(M, D, R, H, T)$ nằm trên một đường tròn. Khi đó:*

a) *Nếu $M$ nằm trên đường tròn $(O)$ thì mỗi bộ ba điểm $(P, T, H)$; $(T, Q, R)$; $(P, Q, K)$; $(H, K, R)$ cùng nằm trên một đường thẳng, lần lượt là đường thẳng Simson mở rộng của điểm $M$ đối với các tam giác $ABD, BCD, ABC, ADC$ (Hình 2).*

b) *Nếu $M$ không nằm trên đường tròn $(O)$ và không nằm trong phần góc đối đỉnh của các góc trong của tứ giác $ABCD$ thì các đường thẳng $MP, MT, MH$ theo thứ tự cắt các đường thẳng $QK, QR, KR$ theo ba điểm cùng nằm trên một đường thẳng (đường thẳng Simson mở rộng của điểm $M$ đối với tam giác $KQR$).*

*(Áp dụng Bài toán 2 ta có lời giải Bài toán 3).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/381/figures/04-hinh-2.svg' | relative_url }}" alt="Hình 2 — Đường thẳng Simson mở rộng trong tứ giác nội tiếp ABCD">
  <figcaption>Hình 2</figcaption>
</figure>

Ta còn có bài toán tương tự về đường thẳng Simson ứng với hai điểm trên đường tròn được phát biểu như sau:

### Bài toán 4

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$; $M$ và $N$ là hai điểm trên đường tròn. Gọi $d$ và $\Delta$ là hai đường thẳng Simson mở rộng ứng với các điểm $M, N$ và góc $\widehat{MAN}$. Chứng minh rằng góc tạo bởi $d$ và $\Delta$ hoặc bằng $\widehat{MAN}$ hoặc bằng $180^\circ - \widehat{MAN}$.* (Bạn đọc tự chứng minh).

**Chú ý.** Khi $M, N$ đối xứng nhau qua $O$ thì hai đường thẳng $d$ và $\Delta$ vuông góc với nhau. Kết quả này đã có trong nhiều tài liệu.
