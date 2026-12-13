---
layout: thtt_article
title: "Lời giải đề thi lượng giác trong kỳ thi học sinh giỏi toán lớp 10 toàn miền Bắc niên khóa 1964–1965"
slug: "06-loi-giai-de-thi-luong-giac-hsg-toan-lop-10-1964-1965"
section: "Các đề toán thi"
author: "Ban Biên tập"
issue: 13
month: "10"
year: 1965
magazine_pages: "9–10"
lang: vi
permalink: /thtt/13/06-loi-giai-de-thi-luong-giac-hsg-toan-lop-10-1964-1965/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/13/photos/banner-cac-de-toan-thi.webp' | relative_url }}" alt="Tiêu đề chuyên mục Các đề toán thi">
</figure>

**Đề bài.** Tại một thời điểm ban đầu $t = 0$, chiếc tàu thủy của hải quân ta ở vị trí ban đầu $O$ phát hiện một chiếc tàu của địch ở vị trí ban đầu $A$, cách tàu ta là $OA = a$ và đang chạy với một tốc độ $v$ không đổi trên đường thẳng vuông góc với $OA$. Để đuổi bắn địch, tàu ta mở máy chạy với tốc độ $u$ không đổi trên một đường thẳng làm một góc nhọn $\varphi$ với đường $OA$.

1. Khi $\varphi$ đã được chọn, hỏi khoảng cách cực tiểu đạt được giữa tàu ta và tàu địch là bao nhiêu?
   Các tốc độ $u, v$ phải thỏa mãn điều kiện gì thì cực tiểu ấy có thể triệt tiêu?
2. Nếu điều kiện ấy không được thỏa mãn thì phải chọn $\varphi$ như thế nào để khoảng cách cực tiểu ở trên là ngắn nhất? Khi đạt khoảng cách ngắn nhất ấy thì hướng ta phải bắn vào tàu địch làm một góc bao nhiêu với đường đi của tàu ta?

## Lời giải

### Câu 1

Ta hãy gọi vị trí của tàu ta và tàu địch tại thời điểm $t$ là $O_t$ và $A_t$. Bình phương của khoảng cách giữa $O_t$ và $A_t$ (Hình 1) là:

$$\begin{aligned}
D &= (a - ut\cos\varphi)^2 + (vt - ut\sin\varphi)^2 \\
  &= (u^2 + v^2 - 2uv\sin\varphi)t^2 - 2au\cos\varphi\, t + a^2.
\end{aligned}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/13/figures/fig-08-de-thi-hinh1.svg' | relative_url }}" alt="Hình 1: Vị trí tàu ta Ot và tàu địch At tại thời điểm t">
  <figcaption>Hình 1 — Vị trí của hai tàu tại thời điểm $t$.</figcaption>
</figure>

Khoảng cách là một số dương nên nó sẽ đạt cực tiểu cùng với bình phương $D$ của nó. Một điều kiện cần để $D$ đạt cực tiểu là đạo hàm của nó theo $t$ phải triệt tiêu:

$$D' = 2(u^2 + v^2 - 2uv\sin\varphi)t - 2au\cos\varphi = 0.$$

Điều kiện ấy cũng là đủ, vì $D$ là một hàm số bậc hai của $t$, mà hệ số của $t^2$ là luôn luôn dương (vì $\varphi$ là một góc nhọn $\ne 90^\circ$):

$$u^2 + v^2 - 2uv\sin\varphi > u^2 + v^2 - 2uv = (u - v)^2 \ge 0.$$

Như vậy nếu ta gọi $t_m$ là thời điểm mà tại đó $D$ đạt cực tiểu $D_m$ thì ta có:

$$t_m = \frac{au\cos\varphi}{u^2 + v^2 - 2uv\sin\varphi},$$

$$\begin{aligned}
D_m &= -\frac{\Delta'}{u^2 + v^2 - 2uv\sin\varphi} \\
    &= -\frac{a^2u^2\cos^2\varphi - a^2(u^2 + v^2 - 2uv\sin\varphi)}{u^2 + v^2 - 2uv\sin\varphi} \\
    &= \frac{a^2(u\sin\varphi - v)^2}{u^2 + v^2 - 2uv\sin\varphi}.
\end{aligned}$$

Vậy khoảng cách cực tiểu, khi $\varphi$ đã được chọn, là:

$$d_m = \frac{a\lvert u\sin\varphi - v\rvert}{\sqrt{u^2 + v^2 - 2uv\sin\varphi}}.$$

Khoảng cách cực tiểu này phụ thuộc vào góc $\varphi$. Vấn đề đặt ra là có thể nào chọn $\varphi$ để cho cực tiểu ấy triệt tiêu được không? Rõ ràng là $d_m$ chỉ triệt tiêu khi $u\sin\varphi - v = 0$. Vì $\sin\varphi$ phải nhỏ hơn $1$ nên muốn có thể chọn được một góc như thế ta phải có điều kiện:

$$v < u,$$

tức là tốc độ tàu ta phải lớn hơn tốc độ tàu địch. Điều kiện ấy cũng là đủ vì lúc ấy ta chỉ cần chọn $\varphi$ sao cho $\sin\varphi = \frac{v}{u}$.

Ta cũng có thể thấy ngay điều kiện này bằng hình học. Gọi $H$ là giao điểm của đường đi của hai tàu (Hình 2) thì với sự lựa chọn $\varphi$ như trên ta sẽ có:

$$\frac{AH}{OH} = \sin\varphi = \frac{v}{u},$$

tức là hai tàu cùng đến điểm $H$ vào một lúc, đó là lúc mà khoảng cách triệt tiêu. Đáng chú ý là trong trường hợp này đường nối hai tàu luôn luôn song song với $OA$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/13/figures/fig-09-de-thi-hinh2.svg' | relative_url }}" alt="Hình 2: Tam giác OAH khi sin phi = v/u">
  <figcaption>Hình 2 — Cách nhìn hình học khi $v < u$ và $\sin\varphi = \frac{v}{u}$.</figcaption>
</figure>

**Chú thích.** Nhiều thí sinh trả lời điều kiện để khoảng cách có thể triệt tiêu là: $\sin\varphi = \frac{v}{u}$. Như thế là không đúng vì hai lẽ: một là không nhất thiết phải chọn $\varphi$ được như thế mà phải có $v < u$; hai là nếu thêm điều kiện $v < u$ thì đẳng thức $\sin\varphi = \frac{v}{u}$ là điều kiện để khoảng cách *chắc chắn* triệt tiêu chứ không phải là *có thể* triệt tiêu. Vậy điều kiện để khoảng cách có thể triệt tiêu chỉ là: $v < u$.

### Câu 2

Nếu điều kiện trên không được thỏa mãn thì hoặc $v = u$ hoặc $v > u$.

Ta hãy xét ngay trường hợp $v = u$. Lúc ấy ta có:

$$d_m = \frac{a\lvert u\sin\varphi - u\rvert}{\sqrt{u^2 + u^2 - 2u^2\sin\varphi}} = a\sqrt{\frac{1 - \sin\varphi}{2}} = a\sin\left[\frac{1}{2}\left(\frac{\pi}{2} - \varphi\right)\right].$$

Ta thấy rằng trong trường hợp này $d_m$ không thể triệt tiêu được vì luôn luôn $\sin\varphi < 1$, nhưng muốn làm bé bao nhiêu cũng được, quý hồ ta chọn $\varphi$ khá gần $\frac{\pi}{2}$. Vậy ở đây không có khoảng cách cực tiểu ngắn nhất: khi $\varphi$ tiến đến $\frac{\pi}{2}$ thì $d_m$ tiến đến $0$, nhưng không bao giờ đạt giá trị $0$.

Vì lẽ trên, nên trong câu hỏi này ta chỉ xét trường hợp $v > u$ và tìm xem với góc $\varphi$ nào thì $d_m$ (tức là $D_m$) sẽ bé nhất. Ta lấy đạo hàm của $D_m$ theo $\varphi$:

$$D_m' = \frac{2a^2u^2\cos\varphi\,(v - u\sin\varphi)}{(u^2 + v^2 - 2uv\sin\varphi)^2} \cdot (v\sin\varphi - u).$$

Vì $\varphi$ là góc nhọn và $v > u > u\sin\varphi$, nên thừa số thứ nhất luôn luôn dương và đạo hàm này chỉ triệt tiêu khi thừa số thứ hai $v\sin\varphi - u$ triệt tiêu, tức là khi:

$$\sin\varphi = \frac{u}{v} \quad \text{hay} \quad \varphi = \varphi_0 = \arcsin\left(\frac{u}{v}\right).$$

Vì $\varphi$ là góc nhọn nên $\sin\varphi$ là một hàm tăng của $\varphi$, vậy khi $\varphi$ đi qua giá trị $\varphi_0$ thì đạo hàm của $D_m$ chuyển từ âm sang dương và nó đạt giá trị bé nhất khi $\varphi = \varphi_0$. Tóm lại ta phải chọn $\varphi$ sao cho:

$$\sin\varphi = \frac{u}{v}.$$

Có thể chọn $\varphi$ như thế được, vì ta đang ở trong trường hợp $u < v$.

Khi đã chọn $\varphi$ như trên, thì khoảng cách ngắn nhất sẽ đạt được tại thời điểm:

$$t_m = \frac{au\cos\varphi_0}{u^2 + v^2 - 2uv\sin\varphi_0} = \frac{au\sqrt{1 - \frac{u^2}{v^2}}}{u^2 + v^2 - 2u^2} = \frac{au}{v\sqrt{v^2 - u^2}}.$$

Nếu gọi $O_m$ và $A_m$ là vị trí của hai tàu tại thời điểm ấy thì ta có:

$$\overline{OA_m} = vt_m = \frac{au}{\sqrt{v^2 - u^2}} = a\tan\varphi_0.$$

*(Chú thích: ký hiệu $\overline{AA_m} = vt_m = a\tan\varphi_0$.)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/13/figures/fig-10-de-thi-hinh3.svg' | relative_url }}" alt="Hình 3: Điểm Am nằm trên đường thẳng OOm">
  <figcaption>Hình 3 — Vị trí $O_m, A_m$ khi đạt khoảng cách ngắn nhất.</figcaption>
</figure>

Như vậy thì rõ ràng là $A_m$ nằm trên đường $OO_m$ (Hình 3), tức là hướng tàu ta phải bắn vào tàu địch trùng với hướng đi của tàu ta (góc bằng $0^\circ$). Đó là một điều kiện thuận tiện để bắn địch.

**Chú thích.** Câu này nhiều thí sinh làm không được hoặc lúng túng chính vì không hiểu chính xác «điều kiện» nói ở cuối câu 1, cho nên không hiểu dứt khoát rằng trong câu này ta chỉ xét trường hợp $v > u$, do đó không thể đặt vấn đề rõ và tính toán gọn (chẳng hạn thấy rằng ở đây $v - u\sin\varphi$ luôn luôn dương).

Nhìn chung cả bài, khuyết điểm các thí sinh là khi nhận đầu bài đặt bút tính ngay mà không đặt vấn đề hình dung hiện tượng trên đại thể đã. Nếu ta bắt đầu hình dung hiện tượng thì chưa tính toán cũng cảm thấy ngay rằng muốn bắt được tàu địch tức là muốn cho khoảng cách triệt tiêu thì tàu ta phải nhanh hơn tàu địch đã. Nếu nhanh hơn thì bằng một suy luận hình học đơn giản cũng thấy ngay phải đi như thế nào để bắt địch. Còn nếu tàu ta chậm hơn thì rõ ràng không thể bắt được địch (vì góc tại $A$ là vuông) mà chỉ có thể tìm cách đi cho gần nhất để bắn, và tìm xem đến lúc ấy sẽ phải bắn về hướng nào. Nếu hình dung được như thế thì thấy ngay phương hướng tính toán, cách trả lời, nắm được các điều kiện để làm gọn tính toán.

Ngoài ra thường các thí sinh còn có một số nhược điểm về tính toán. Chẳng hạn không biết thay việc tìm cực tiểu của khoảng cách bằng việc tìm cực tiểu của bình phương của nó, xét cực tiểu chưa chặt chẽ, ngược lại có khi biện luận dài dòng vô ích, như lập cả một bảng biến thiên để xét một cực tiểu đơn giản.
