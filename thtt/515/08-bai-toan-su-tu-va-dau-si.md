---
layout: thtt_article
title: "Bài toán Sư tử và Đấu sĩ"
slug: "08-bai-toan-su-tu-va-dau-si"
section: "Bạn có biết?"
author: "Hoàng Đức Tân (Hà Nội) sưu tầm và biên soạn"
issue: 515
month: 5
year: 2020
magazine_pages: "32–33, 36"
pages: "32–33, 36"
lang: vi
permalink: /thtt/515/08-bai-toan-su-tu-va-dau-si/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/sec-ban-co-biet.webp' | relative_url }}" alt="Chuyên mục Bạn có biết?">
</figure>

Cuối thập niên 1930, nhà toán học Đức – Anh Richard Rado đặt ra bài toán nổi tiếng sau:

> *Sư tử và Đấu sĩ (mỗi đối tượng coi là một chất điểm) di chuyển trong một đấu trường hình tròn đóng với cùng tốc độ tối đa. Liệu Sư tử có thể bắt được Đấu sĩ trong thời gian hữu hạn hay không?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/su-tu-dau-si-minh-hoa.webp' | relative_url }}" alt="Minh họa Sư tử và Đấu sĩ trong đấu trường">
</figure>

Bài toán được J. E. Littlewood phổ biến rộng rãi trong tuyển tập của ông. Ban đầu, R. Rado nêu một "lời giải đơn giản" tưởng như đúng suốt gần hai mươi năm, trước khi giáo sư Đại học Cambridge Abram S. Besicovitch (năm 1952) tìm ra đáp án bất ngờ ngược lại.

## "Lời giải" của R. Rado

Gọi $O$ là tâm đấu trường bán kính $1$, $L$ là Sư tử và $M$ là Đấu sĩ. Rado giả định rằng $L$ xuất phát từ tâm $O$, luôn giữ vị trí trên bán kính $OM$ và tiến sát $M$ với tốc độ tối đa, còn $M$ chạy dọc biên hình tròn bán kính $1$. Khi đó quỹ đạo của $L$ là đường tròn nhỏ tâm $S$, bán kính $\frac{1}{2}$, tiếp xúc ngoài với đường tròn biên tại $P$ và tiếp xúc $OM$ tại $O$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-08-h1.svg' | relative_url }}" alt="Hình 1: Vị trí Sư tử và Đấu sĩ theo R. Rado">
  <figcaption>Hình 1. Vị trí của Sư tử và Đấu sĩ, với Đấu sĩ chạy dọc đường tròn và Sư tử luôn ở trên bán kính $OM$</figcaption>
</figure>

Thật vậy, khi cung $\widehat{MM'}$ trên đường tròn bán kính $1$ có độ dài $\varphi$ thì $\widehat{MOM'} = \varphi \Rightarrow \widehat{OSL'} = 2\varphi$, nên độ dài cung $\widehat{OL'}$ trên đường tròn nhỏ bán kính $\frac{1}{2}$ cũng bằng $\frac{1}{2} \cdot 2\varphi = \varphi$. Do đó trong cùng thời gian $M$ đi tới $P$ thì $L$ cũng tới $P$ và bắt được $M$ sau quãng đường $\pi$. Tương tự với góc $\psi$, độ dài cung $\widehat{M'P}$ bằng $2\psi$ cũng bằng độ dài cung $\widehat{L'P}$.

Tuy nhiên, lập luận này mắc sai lầm ở giả định: Đấu sĩ không hề bị ép phải chạy dọc biên đấu trường!

## Lời giải của A. S. Besicovitch (1952)

Besicovitch chứng minh rằng **Đấu sĩ có thể tránh bị bắt mãi mãi** nếu chạy theo một đường gấp khúc thích hợp nằm hoàn toàn bên trong đấu trường.

Giả sử lúc đầu Đấu sĩ ở điểm $M_0$ bên trong hình tròn đơn vị với $OM_0 = 1 - \varepsilon < 1$. Quy nạp: đã dựng $M_{k-1}$; khi Đấu sĩ tới $M_{k-1}$ thì Sư tử ở $L_{k-1} \ne M_{k-1}$. Chọn điểm $M_k$ sao cho $M_{k-1}M_k \perp OM_{k-1}$, độ dài $l_k$, và hướng về nửa mặt phẳng bờ $OM_{k-1}$ không chứa $L_{k-1}$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-08-h2.svg' | relative_url }}" alt="Hình 2: Đường chạy gấp khúc của Đấu sĩ theo Besicovitch">
  <figcaption>Hình 2. Đường chạy gấp khúc của Đấu sĩ</figcaption>
</figure>

Khi Đấu sĩ chạy hết đoạn $M_{k-1}M_k$ với tốc độ tối đa, Sư tử không thể bắt kịp anh ta trên đoạn này (vì khoảng cách từ $L_{k-1}$ tới mọi điểm trên đoạn $M_{k-1}M_k$ đều lớn hơn khoảng cách từ $M_{k-1}$ tới điểm đó). Tổng độ dài đường gấp khúc $M_0M_1M_2\dots$ là $\sum_{k=1}^{\infty} l_k$. Nếu chuỗi này phân kì ($\sum_{k=1}^{\infty} l_k = \infty$) thì Đấu sĩ sẽ chạy mãi mãi mà không bao giờ bị bắt.

Mặt khác, theo định lý Pythagore, bình phương khoảng cách $OM_n$ bằng:
$$OM_n^2 = (1 - \varepsilon)^2 + \sum_{k=1}^{n} l_k^2 < 1 - \varepsilon + \sum_{k=1}^{n} l_k^2.$$
Vậy đường gấp khúc luôn nằm gọn trong hình tròn đơn vị miễn là $\sum_{k=1}^{\infty} l_k^2 < \varepsilon$.

Ta chỉ cần chọn $l_k = c k^{-3/4}$ với $c = \frac{\varepsilon}{2}$ (hoặc $l_k = (k + s)^{-3/4}$ với $s$ đủ lớn). Khi đó $\sum_{k=1}^{\infty} l_k = \infty$ và:
$$\sum_{k=1}^{\infty} l_k^2 = c^2 \sum_{k=1}^{\infty} k^{-3/2} < c^2\left(1 + \int_1^{\infty} x^{-3/2}\,dx\right) = 3c^2 < \varepsilon.$$
Bài toán được chứng minh trọn vẹn.

## Một số biến thể thú vị

H. T. Croft (1964) chứng minh rằng nếu Đấu sĩ chạy dọc một đường cong có độ cong bị chặn đều thì một con Sư tử thông minh sẽ bắt được anh ta (không nhất thiết ở trên bán kính $OM$). Ông cũng xét bài toán nhiều chiều:

- **Các con chim bắt một con ruồi:** Trong hình cầu đơn vị đóng $d$ chiều, các con chim và con ruồi có cùng tốc độ tối đa. Hỏi cần tối thiểu bao nhiêu con chim để bắt được con ruồi?
  Kết quả: với $d = 2$, $1$ con chim không đủ nhưng $2$ con chim là đủ; tổng quát trong không gian $d$ chiều, $d - 1$ con chim không đủ, còn $d$ con chim là đủ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/chim-bat-ruoi.webp' | relative_url }}" alt="Minh họa bài toán các con chim bắt một con ruồi">
</figure>

- **Hai con Sư tử trên một sân gôn (bài toán mở của Littlewood):** Liệu hai con Sư tử có luôn bắt được một Đấu sĩ trên sân gôn có nhiều hồ nước (biên hồ đủ trơn, cả hai không được bước xuống hồ) hay không?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/su-tu-san-golf.webp' | relative_url }}" alt="Hình 3: Các con Sư tử đang cố bắt một Đấu sĩ trên sân gôn">
  <figcaption>Hình 3. Các con Sư tử đang cố bắt một Đấu sĩ</figcaption>
</figure>

## Tài liệu tham khảo

1. John E. Littlewood, *Littlewood's Miscellany* (ed. B. Bollobás), Cambridge University Press, 1986.
2. Béla Bollobás, *The Art of Mathematics — Coffee Time in Memphis*, Cambridge University Press, 2006.
3. Béla Bollobás, Imre Leader, Mark Walters, *Lion and man — can both win?*, 2009.
4. Hallard T. Croft, *"Lion and man": a postscript*, Journal of the London Mathematical Society 39, 385–390 (1964).
5. Vladimir Janković, *About a man and lions*, Matematički Vesnik 2, 359–361 (1978).
6. Paul J. Nahin, *Chases and Escapes — The Mathematics of Pursuit and Evasion*, Princeton University Press, 2007.
