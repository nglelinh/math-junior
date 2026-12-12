---
layout: thtt_article
title: "Phương trình bậc ba"
issue: 584
order: 8
section: "Phương pháp giải toán"
author: "Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)"
pages: "33–40"
permalink: /thtt/584/phuong-trinh-bac-ba/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/photos/sec-phuong-phap.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

Phương trình bậc ba đã được nghiên cứu từ rất sớm, xuất hiện trong các công trình của các nhà toán học Ấn Độ cổ đại (khoảng 400 TCN – 200 CN) và được Omar Khayyám (thế kỷ XI) giải bằng hình học qua giao điểm các đường conic. Sang thế kỷ XVI, Scipione del Ferro, Niccolò Tartaglia và Gerolamo Cardano (*Ars Magna*, 1545) tìm ra và công bố công thức đại số giải phương trình bậc ba, đồng thời đặt nền móng cho sự ra đời của số phức (được Rafael Bombelli phát triển). Tiếp đó, Lodovico Ferrari giải được phương trình bậc bốn, còn Niels Henrik Abel và Évariste Galois chứng minh phương trình tổng quát bậc lớn hơn bốn không giải được bằng căn thức, mở ra đại số hiện đại.

Mọi phương trình đa thức bậc $$n \in \mathbb{N}^*$$ hệ số phức có đúng $$n$$ nghiệm phức tính cả bội; riêng phương trình bậc ba hệ số thực luôn có ít nhất một nghiệm thực và không quá ba nghiệm thực.

## 1. Phương trình bậc ba trên tập số thực

Phương trình bậc ba có dạng

$$ax^3 + bx^2 + cx + d = 0 \qquad (1), \qquad a, b, c, d \in \mathbb{R},\; a \ne 0.$$

Nếu $$x = x_0$$ là nghiệm của $$(1)$$ thì vế trái phân tích được thành $$(x - x_0)(ax^2 + a_1 x + a_2)$$ với $$a_1, a_2 \in \mathbb{R}$$.

*Lưu ý.* Nếu $$a, b, c, d \in \mathbb{Z}$$ và $$(1)$$ có nghiệm hữu tỉ $$x_0 = \dfrac{u}{v} \ne 0$$ tối giản ($$u \in \mathbb{Z}^*, v \in \mathbb{N}^*$$) thì $$u \mid d$$ và $$v \mid a$$ (đặc biệt nếu $$\lvert a \rvert = 1$$ thì mọi nghiệm hữu tỉ đều là nghiệm nguyên).

## 2. Định lý Viète với phương trình bậc ba

### 2.1. Định lý Viète thuận

Nếu phương trình bậc ba $$(1)$$ có ba nghiệm $$x_1, x_2, x_3$$ (không nhất thiết phân biệt) thì:

$$\begin{cases} x_1 + x_2 + x_3 = -\dfrac{b}{a}, \\[4pt] x_1 x_2 + x_2 x_3 + x_3 x_1 = \dfrac{c}{a}, \\[4pt] x_1 x_2 x_3 = -\dfrac{d}{a}. \end{cases}$$

### 2.2. Định lý Viète đảo

Nếu $$u, v, w, p_1, p_2, p_3 \in \mathbb{R}$$ thỏa mãn $$u + v + w = p_1$$, $$uv + vw + wu = p_2$$, $$uvw = p_3$$ thì $$u, v, w$$ là ba nghiệm thực của phương trình bậc ba:

$$x^3 - p_1 x^2 + p_2 x - p_3 = 0. \qquad (2)$$

**Thí dụ 1.** Cho ba số thực $$a, b, c$$ thay đổi thỏa mãn $$a + b + c = 4$$, $$ab + bc + ca = 5$$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $$P = abc$$.

*Lời giải.* Xét phương trình $$(x - a)(x - b)(x - c) = 0 \iff x^3 - 4x^2 + 5x - P = 0$$ $$(3)$$. Hàm số $$f(x) = x^3 - 4x^2 + 5x - P$$ có $$f'(x) = 3x^2 - 8x + 5 = 0 \iff x = 1$$ hoặc $$x = \dfrac{5}{3}$$.

Vì $$(3)$$ có ba nghiệm thực $$a, b, c$$ nên

$$f(1)\,f\!\left(\dfrac{5}{3}\right) \le 0 \iff (2 - P)\left(\dfrac{50}{27} - P\right) \le 0 \iff \dfrac{50}{27} \le P \le 2.$$

Vậy $$\max P = 2$$ (khi hai số bằng $$1$$, số còn lại bằng $$2$$) và $$\min P = \dfrac{50}{27}$$ (khi hai số bằng $$\dfrac{5}{3}$$, số còn lại bằng $$\dfrac{2}{3}$$).

## 3. Một số phương pháp giải phương trình bậc ba

### 3.1. Phương pháp nhẩm nghiệm

Nếu nhẩm được một nghiệm $$x = x_0$$ của $$(1)$$ thì đưa phương trình về dạng tích $$(x - x_0)(ax^2 + a_1 x + a_2) = 0$$.

**Thí dụ 2.** Tìm tất cả giá trị của tham số $$m$$ để phương trình $$x^3 - (m + 1)x^2 - (m - 1)x + 2m - 1 = 0$$ có ba nghiệm thực phân biệt $$x_1, x_2, x_3$$ thỏa mãn $$x_1^2 + x_2^2 + x_3^2 \le \dfrac{5}{4}$$.

*Lời giải.* Biến đổi phương trình thành $$(x - 1)(x^2 - mx - 2m + 1) = 0$$. Phương trình luôn có nghiệm $$x_3 = 1$$, nên có ba nghiệm thực phân biệt khi và chỉ khi $$x^2 - mx - 2m + 1 = 0$$ có hai nghiệm phân biệt khác $$1$$:

$$\begin{cases} \Delta = m^2 + 8m - 4 > 0 \\ 1^2 - m - 2m + 1 \ne 0 \end{cases} \iff m > -4 + 2\sqrt{5} \;\left(m \ne \dfrac{2}{3}\right) \text{ hoặc } m < -4 - 2\sqrt{5}. \qquad (4)$$

Theo hệ thức Viète, $$x_1 + x_2 = m$$, $$x_1 x_2 = 1 - 2m$$, nên

$$x_1^2 + x_2^2 + x_3^2 = 1 + (x_1 + x_2)^2 - 2x_1 x_2 = m^2 + 4m - 1 \le \dfrac{5}{4} \iff -\dfrac{9}{2} \le m \le \dfrac{1}{2}. \qquad (5)$$

Kết hợp $$(4)$$ và $$(5)$$ được $$2\sqrt{5} - 4 < m \le \dfrac{1}{2}$$.

**Thí dụ 3.** Chứng minh rằng $$\cos\dfrac{\pi}{5} = \dfrac{\sqrt{5} + 1}{4}$$ và $$\cos\dfrac{2\pi}{5} = \dfrac{\sqrt{5} - 1}{4}$$.

*Lời giải.* Xét phương trình $$4x^3 - 3x = 2x^2 - 1 \iff (x - 1)(4x^2 + 2x - 1) = 0$$, có tập nghiệm $$\left\{1;\; \dfrac{-1 - \sqrt{5}}{4};\; \dfrac{-1 + \sqrt{5}}{4}\right\}$$.

Vì mọi nghiệm đều có giá trị tuyệt đối không vượt quá $$1$$, đặt $$x = \cos t$$ thì $$4\cos^3 t - 3\cos t = 2\cos^2 t - 1 \iff \cos 3t = \cos 2t \iff t = k\dfrac{2\pi}{5}$$ ($$k \in \mathbb{Z}$$). Thay $$k = 0, 1, 2, 3, 4$$ và rút gọn $$\cos\dfrac{8\pi}{5} = \cos\dfrac{2\pi}{5}$$, $$\cos\dfrac{6\pi}{5} = \cos\dfrac{4\pi}{5} = -\cos\dfrac{\pi}{5}$$, thu được tập nghiệm $$\left\{1;\; -\cos\dfrac{\pi}{5};\; \cos\dfrac{2\pi}{5}\right\}$$. So sánh dấu của các phần tử suy ra $$\cos\dfrac{\pi}{5} = \dfrac{\sqrt{5} + 1}{4}$$ và $$\cos\dfrac{2\pi}{5} = \dfrac{\sqrt{5} - 1}{4}$$.

### 3.2. Phương pháp đưa về cùng lũy thừa

Biến đổi $$(1)$$ về dạng $$A(a_1 x + a_2)^3 = B(b_1 x + b_2)^3$$ rồi lấy căn bậc ba hai vế.

**Thí dụ 4.** Giải phương trình $$125x^3 + 75x^2 + 15x - 1 = 0$$.

*Lời giải.* Phương trình tương đương $$(5x + 1)^3 = 2 \iff x = \dfrac{\sqrt[3]{2} - 1}{5}$$.

**Thí dụ 5.** Giải phương trình $$2x^3 + 3x^2 - 3x + 1 = 0$$ (xem thêm Thí dụ 6 và Thí dụ 9).

*Lời giải.* Biến đổi thành $$3x^3 = (x - 1)^3 \iff x = \dfrac{1}{1 - \sqrt[3]{3}} = -\dfrac{1}{2}\left(1 + \sqrt[3]{3} + \sqrt[3]{9}\right)$$.

### 3.3. Phương pháp tổng hợp

Chia hai vế $$(1)$$ cho $$a \ne 0$$ và đặt $$x = y - \dfrac{b}{3a}$$, ta đưa $$(1)$$ về dạng khuyết

$$y^3 + my = n, \qquad (6)$$

trong đó

$$m = \dfrac{3ac - b^2}{3a^2}, \qquad n = \dfrac{9abc - 2b^3 - 27a^2 d}{27a^3}.$$

- Nếu $$m = 0$$ ($$3ac = b^2$$): $$y^3 = n \implies x = \dfrac{-b + \sqrt[3]{b^3 - 27a^2 d}}{3a}$$.
- Nếu $$m \ne 0$$: đặt $$y = \sqrt{\dfrac{\lvert m \rvert}{3}}\cdot 2t$$ và $$p = \dfrac{3\sqrt{3}\,n}{2\lvert m \rvert\sqrt{\lvert m \rvert}}$$:
  - Khi $$m > 0$$, phương trình trở thành $$4t^3 + 3t = p$$ $$(7)$$. Đặt $$t = \dfrac{1}{2}\left(u - \dfrac{1}{u}\right)$$ ($$u \ne 0$$), ta được $$u^6 - 2pu^3 - 1 = 0 \iff u^3 = p \pm \sqrt{p^2 + 1}$$, suy ra nghiệm duy nhất:

$$x = \sqrt{\dfrac{m}{3}}\left(\sqrt[3]{p + \sqrt{p^2 + 1}} + \sqrt[3]{p - \sqrt{p^2 + 1}}\right) - \dfrac{b}{3a}.$$

  - Khi $$m < 0$$, phương trình trở thành $$4t^3 - 3t = p$$ $$(8)$$:
    - Nếu $$\lvert p \rvert \le 1$$ thì $$\lvert t \rvert \le 1$$; đặt $$t = \cos u$$ thu được $$\cos 3u = p$$, nên $$(1)$$ có ba nghiệm thực:

$$x = 2\sqrt{\dfrac{\lvert m \rvert}{3}}\cos\left(\dfrac{1}{3}\arccos p + k\dfrac{2\pi}{3}\right) - \dfrac{b}{3a}, \qquad k \in \{-1; 0; 1\}.$$

    - Nếu $$\lvert p \rvert > 1$$ thì $$\lvert t \rvert > 1$$; đặt $$t = \dfrac{1}{2}\left(u + \dfrac{1}{u}\right)$$ ($$u \ne 0$$) thu được $$u^6 - 2pu^3 + 1 = 0 \iff u^3 = p \pm \sqrt{p^2 - 1}$$, nên $$(1)$$ có nghiệm duy nhất:

$$x = \sqrt{\dfrac{\lvert m \rvert}{3}}\left(\sqrt[3]{p + \sqrt{p^2 - 1}} + \sqrt[3]{p - \sqrt{p^2 - 1}}\right) - \dfrac{b}{3a}.$$

**Thí dụ 6.** Giải phương trình $$2x^3 + 3x^2 - 3x + 1 = 0$$.

*Lời giải.* Đặt $$x = y - \dfrac{1}{2}$$ thu được $$y^3 - \dfrac{9}{4}y = -\dfrac{3}{2}$$. Đặt $$y = \sqrt{3}\,t$$ được $$4t^3 - 3t = -\dfrac{2}{\sqrt{3}}$$ (có $$\left\lvert -\dfrac{2}{\sqrt{3}} \right\rvert > 1$$). Đặt $$t = \dfrac{1}{2}\left(u + \dfrac{1}{u}\right)$$ thu được $$u^6 + \dfrac{4}{\sqrt{3}}u^3 + 1 = 0 \iff u^3 = -\sqrt{3}$$ hoặc $$u^3 = -\dfrac{1}{\sqrt{3}}$$. Suy ra $$t = -\dfrac{1}{2}\left(\sqrt[6]{3} + \dfrac{1}{\sqrt[6]{3}}\right)$$, $$y = -\dfrac{1}{2}\left(\sqrt[3]{9} + \sqrt[3]{3}\right)$$ và nghiệm duy nhất $$x = -\dfrac{1}{2}\left(1 + \sqrt[3]{3} + \sqrt[3]{9}\right)$$.

**Thí dụ 7.** Giải phương trình $$8x^3 - 6x - 1 = 0$$ (xem thêm Thí dụ 10).

*Lời giải.* Phương trình tương đương $$4x^3 - 3x = \dfrac{1}{2}$$. Vì $$\left\lvert \dfrac{1}{2} \right\rvert < 1$$ nên $$\lvert x \rvert < 1$$. Đặt $$x = \cos t$$ ($$0 < t < \pi$$) được $$\cos 3t = \cos\dfrac{\pi}{3} \iff t = \pm\dfrac{\pi}{9} + k\dfrac{2\pi}{3}$$. Với $$0 < t < \pi$$ ta chọn $$t \in \left\{\dfrac{\pi}{9};\; \dfrac{5\pi}{9};\; \dfrac{7\pi}{9}\right\}$$, cho ba nghiệm:

$$x = \cos\dfrac{\pi}{9}, \qquad x = -\cos\dfrac{2\pi}{9}, \qquad x = -\cos\dfrac{4\pi}{9}.$$

**Thí dụ 8.** Giải phương trình $$4x^3 + 12x^2 + 15x + 6 = 0$$.

*Lời giải.* Đặt $$x = y - 1$$ được $$4y^3 + 3y - 1 = 0$$ (có nghiệm duy nhất vì hàm đồng biến trên $$\mathbb{R}$$). Đặt $$y = \dfrac{1}{2}\left(u - \dfrac{1}{u}\right)$$ được $$u^6 - 2u^3 - 1 = 0 \iff u^3 = 1 \pm \sqrt{2}$$, nên $$y = \dfrac{1}{2}\left(\sqrt[3]{1 + \sqrt{2}} + \sqrt[3]{1 - \sqrt{2}}\right)$$ và nghiệm duy nhất là $$x = \dfrac{1}{2}\left(\sqrt[3]{1 + \sqrt{2}} + \sqrt[3]{1 - \sqrt{2}}\right) - 1$$.

### 3.4. Phương pháp Cardano

Từ dạng $$(6)$$: $$y^3 + my = n$$, đặt $$y = u + v$$ với $$u^3 + v^3 = n$$ và $$uv = -\dfrac{m}{3}$$ (hay $$u^3 v^3 = -\dfrac{m^3}{27}$$). Khi đó $$u^3, v^3$$ là hai nghiệm của phương trình bậc hai $$t^2 - nt - \dfrac{m^3}{27} = 0$$ có biệt thức $$\Delta = n^2 + \dfrac{4m^3}{27}$$.

- Nếu $$\Delta \ge 0$$ thì $$t = \dfrac{n \pm \sqrt{\Delta}}{2}$$, cho nghiệm:

$$x = \sqrt[3]{\dfrac{n}{2} + \sqrt{\dfrac{n^2}{4} + \dfrac{m^3}{27}}} + \sqrt[3]{\dfrac{n}{2} - \sqrt{\dfrac{n^2}{4} + \dfrac{m^3}{27}}} - \dfrac{b}{3a}.$$

- Nếu $$\Delta < 0$$ thì $$m < 0$$ và $$t = \dfrac{n \pm i\sqrt{\lvert \Delta \rvert}}{2} \in \mathbb{C}$$ có môđun $$\lvert t \rvert = \dfrac{-m\sqrt{-m}}{3\sqrt{3}}$$. Viết $$t = \dfrac{-m\sqrt{-m}}{3\sqrt{3}}(\cos\varphi \pm i\sin\varphi)$$ với $$\cos\varphi = \dfrac{3\sqrt{3}\,n}{-2m\sqrt{-m}}$$, $$\sin\varphi = \dfrac{3\sqrt{3}\sqrt{\lvert \Delta \rvert}}{-2m\sqrt{-m}}$$, chọn các căn bậc ba $$u, v$$ sao cho $$uv = -\dfrac{m}{3}$$ ta thu được ba nghiệm thực của $$(6)$$:

$$y = \sqrt{\dfrac{-m}{3}}\left(\cos\dfrac{\varphi + k2\pi}{3} + i\sin\dfrac{\varphi + k2\pi}{3}\right) + \sqrt{\dfrac{-m}{3}}\left(\cos\dfrac{-\varphi + h2\pi}{3} + i\sin\dfrac{-\varphi + h2\pi}{3}\right)$$

với cặp $$(k, h)$$ thích hợp, từ đó tính được $$x$$.

**Thí dụ 9.** Giải phương trình $$2x^3 + 3x^2 - 3x + 1 = 0$$ bằng phương pháp Cardano.

*Lời giải.* Đặt $$x = y - \dfrac{1}{2}$$ được $$y^3 - \dfrac{9}{4}y = -\dfrac{3}{2}$$. Đặt $$y = u + v$$ với $$uv = \dfrac{3}{4}$$, $$u^3 + v^3 = -\dfrac{3}{2}$$, suy ra $$u^3, v^3$$ là nghiệm của $$t^2 + \dfrac{3}{2}t + \dfrac{27}{64} = 0$$, tức $$t \in \left\{-\dfrac{3}{8};\; -\dfrac{9}{8}\right\}$$. Do đó $$y = -\dfrac{\sqrt[3]{3} + \sqrt[3]{9}}{2}$$ và $$x = -\dfrac{1}{2}\left(1 + \sqrt[3]{3} + \sqrt[3]{9}\right)$$.

**Thí dụ 10.** Giải phương trình $$8x^3 - 6x - 1 = 0$$ bằng phương pháp Cardano.

*Lời giải.* Viết $$x^3 - \dfrac{3}{4}x = \dfrac{1}{8}$$. Đặt $$x = u + v$$ với $$u^3 + v^3 = \dfrac{1}{8}$$ và $$uv = \dfrac{1}{4}$$, ta có $$t^2 - \dfrac{1}{8}t + \dfrac{1}{64} = 0 \iff t = \dfrac{1}{8}\left(\cos\dfrac{\pi}{3} + i\sin\left(\pm\dfrac{\pi}{3}\right)\right)$$. Chọn ba cặp căn bậc ba $$(u, v)$$ thỏa mãn $$uv = \dfrac{1}{4}$$ rồi cộng $$x = u + v$$, ta thu được ba nghiệm $$x = \cos\dfrac{\pi}{9}$$, $$x = -\cos\dfrac{2\pi}{9}$$, $$x = -\cos\dfrac{4\pi}{9}$$.

## 4. Áp dụng

**Thí dụ 11.** Tính giá trị các biểu thức:

$$S = \cos\dfrac{\pi}{9} - \cos\dfrac{2\pi}{9} - \cos\dfrac{4\pi}{9}, \qquad P = \cos\dfrac{\pi}{9}\cos\dfrac{2\pi}{9} + \cos\dfrac{\pi}{9}\cos\dfrac{4\pi}{9} - \cos\dfrac{2\pi}{9}\cos\dfrac{4\pi}{9},$$

$$Q = \cos\dfrac{\pi}{9}\cos\dfrac{2\pi}{9}\cos\dfrac{4\pi}{9}, \qquad T = \dfrac{1}{\cos^{10}\!\left(\dfrac{\pi}{9}\right)} + \dfrac{1}{\cos^{10}\!\left(\dfrac{5\pi}{9}\right)} + \dfrac{1}{\cos^{10}\!\left(\dfrac{7\pi}{9}\right)}.$$

*Lời giải.* Ba nghiệm của $$8x^3 - 6x - 1 = 0$$ là $$x_1 = \cos\dfrac{\pi}{9}$$, $$x_2 = -\cos\dfrac{4\pi}{9} = \cos\dfrac{5\pi}{9}$$, $$x_3 = -\cos\dfrac{2\pi}{9} = \cos\dfrac{7\pi}{9}$$. Theo định lý Viète:

$$x_1 + x_2 + x_3 = 0, \qquad x_1 x_2 + x_2 x_3 + x_3 x_1 = -\dfrac{3}{4}, \qquad x_1 x_2 x_3 = \dfrac{1}{8}.$$

Suy ra $$S = 0$$, $$P = \dfrac{3}{4}$$, $$Q = \dfrac{1}{8}$$. Đặt $$a = \dfrac{1}{x_1}, b = \dfrac{1}{x_2}, c = \dfrac{1}{x_3}$$ thì $$a + b + c = -6$$, $$ab + bc + ca = 0$$, $$abc = 8$$; do đó $$a, b, c$$ là ba nghiệm của $$x^3 + 6x^2 - 8 = 0$$. Với $$F_k = a^k + b^k + c^k$$ ($$k \in \mathbb{N}^*$$), ta có $$F_1 = -6$$, $$F_2 = 36$$, $$F_3 = -192$$ và hệ thức truy hồi $$F_{k+3} = 8F_k - 6F_{k+2}$$. Tính lần lượt:

- $$F_4 = 1\,104$$, $$F_5 = -6\,336$$, $$F_6 = 36\,480$$,
- $$F_7 = -210\,048$$, $$F_8 = 1\,209\,600$$, $$F_9 = -6\,965\,760$$,
- $$T = F_{10} = 8F_7 - 6F_9 = 40\,114\,176$$.

*Chú ý.* Nếu $$\alpha \ne 0$$ là nghiệm của $$(1)$$ thì $$d \ne 0$$ và $$\dfrac{1}{\alpha}$$ là nghiệm của $$dx^3 + cx^2 + bx + a = 0$$ $$(10)$$.

**Áp dụng vào phương trình bậc bốn (phương pháp Ferrari).** Xét phương trình

$$x^4 + ax^3 + bx^2 + cx + d = 0, \qquad (11)$$

viết lại dưới dạng

$$\left(x^2 + \dfrac{a}{2}x + \dfrac{\alpha}{2}\right)^2 = \left(\dfrac{a^2}{4} - b + \alpha\right)x^2 + \left(\dfrac{a\alpha}{2} - c\right)x + \left(\dfrac{\alpha^2}{4} - d\right). \qquad (12)$$

Chọn $$\alpha$$ sao cho vế phải của $$(12)$$ là bình phương đúng, tức $$\alpha$$ là nghiệm của phương trình bậc ba giải được:

$$\alpha^3 - b\alpha^2 + (ac - 4d)\alpha + (4bd - a^2 d - c^2) = 0. \qquad (13)$$

Thế $$\alpha$$ vào $$(12)$$ sẽ đưa $$(11)$$ về hai phương trình bậc hai.

**Thí dụ 12.** Giải phương trình $$x^4 - 4x^3 + 2x^2 + 4x - 8 = 0$$.

*Lời giải.* Với $$a = -4, b = 2, c = 4, d = -8$$, phương trình $$(13)$$ là $$\alpha^3 - 2\alpha^2 + 16\alpha + 48 = 0 \iff \alpha = -2$$. Thay vào $$(12)$$ được $$(x^2 - 2x - 1)^2 = 9 \iff x^2 - 2x - 1 = \pm 3$$, cho các nghiệm thực $$x = 1 \pm \sqrt{5}$$ (có thể đặt trực tiếp $$x^2 - 2x$$).

**Thí dụ 13.** Giải phương trình $$x^4 - 4x^3 - 4x^2 + 16x - 8 = 0$$.

*Lời giải.* Phương trình $$(13)$$ là $$\alpha^3 + 4\alpha^2 - 32\alpha = 0 \iff \alpha \in \{-8; 0; 4\}$$. Chọn $$\alpha = 0$$, thay vào $$(12)$$ được:

$$(x^2 - 2x)^2 = 8x^2 - 16x + 8 \iff x^2 - 2x = \pm 2\sqrt{2}(x - 1),$$

cho bốn nghiệm $$x = 1 \pm \sqrt{2} \pm \sqrt{3}$$.

## 5. Một số bài tập

1. Tìm $$m$$ để phương trình $$\dfrac{(m - 2)x^2 + (2m + 3)x - 2m}{x + m} = x^2 - x + 1$$ có ba nghiệm thực phân biệt.
2. Giải các phương trình:
   1) $$x^3 + x^2 - 2x + 5 = 0$$;
   2) $$x^3 + 3x^2 + 3x - 1 = 0$$;
   3) $$x^3 - x^2 + 2x + 3 = 0$$;
   4) $$x^3 - 3x + 1 = 0$$.
3. Giải các phương trình:
   1) $$x^4 - 3x^3 + x^2 + 4x - 6 = 0$$;
   2) $$(x + 3)(x + 4)(x + 5)(x + 6) = 8$$;
   3) $$(x + 3)^4 + (x + 5)^4 = 4$$;
   4) $$x^5 - 4x^4 - 3x^3 - 3x^2 - 4x + 1 = 0$$;
   5) $$x^6 + 3x^5 + 6x^4 + 15x^3 + 6x^2 + 3x + 1 = 0$$.
4. Giải và biện luận phương trình theo tham số $$a$$:
   1) $$x^3 + 2ax^2 + a^2 x + a - 1 = 0$$;
   2) $$4x^3 + 4x + \sqrt{\dfrac{16x^3 + 15x - 5a}{4}} = a$$;
   3) $$x^4 = a(x + 1)^2 + 4x + 1$$;
   4) $$x^4 - (2a + 6)x^2 + 4x + a^2 + 2a = 0$$.
5. Cho các số thực $$a, b, c, u_1, u_2, u_3$$. Xét dãy $$(u_n)$$ xác định bởi $$u_{n+3} = (a + b + c)u_{n+2} - (ab + bc + ca)u_{n+1} + (abc)u_n$$, $$\forall n \in \mathbb{N}^*$$. Tìm số hạng tổng quát của $$(u_n)$$.
6. Tính giá trị các biểu thức:
   $$S = \cos\dfrac{\pi}{15} + \cos\dfrac{3\pi}{5} - \cos\dfrac{4\pi}{15},$$
   $$P = \cos\dfrac{\pi}{15}\cos\dfrac{3\pi}{5} - \cos\dfrac{\pi}{15}\cos\dfrac{4\pi}{15} - \cos\dfrac{3\pi}{5}\cos\dfrac{4\pi}{15},$$
   $$Q = \cos\dfrac{\pi}{15}\cos\dfrac{3\pi}{5}\cos\dfrac{4\pi}{15},$$
   $$F = \dfrac{1}{\cos^4\!\left(\dfrac{\pi}{15}\right)} + \dfrac{1}{\cos^4\!\left(\dfrac{3\pi}{5}\right)} + \dfrac{1}{\cos^4\!\left(\dfrac{4\pi}{15}\right)}.$$
7. Cho các số thực $$a, b, c$$ thay đổi thỏa mãn $$a + 2b - 3c = 6$$ và $$2ab - 6bc - 3ca = 9$$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $$P = abc$$.
8. Tìm $$m$$ để phương trình $$\dfrac{1}{3}x^3 - mx^2 + (2m - 1)x - m + 2 = 0$$ có ba nghiệm phân biệt tăng dần lập thành một cấp số cộng.
9. Tìm $$m$$ để đồ thị hàm số $$y = x^3 - (2m + 1)x^2 + (m - 1)x + m + 1$$ cắt trục hoành tại ba điểm phân biệt có hoành độ lớn hơn $$-1$$.
10. Tìm $$m$$ để phương trình $$x^3 - mx - m = 0$$ có ba nghiệm thực phân biệt $$x_1, x_2, x_3$$ thỏa mãn $$x_1^5 + x_2^5 + x_3^5 = 54096$$.
