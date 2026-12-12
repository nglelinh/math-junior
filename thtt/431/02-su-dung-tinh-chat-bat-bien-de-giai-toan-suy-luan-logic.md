---
layout: thtt_article
title: "Sử dụng tính chất bất biến để giải toán suy luận logic"
slug: "02-su-dung-tinh-chat-bat-bien-de-giai-toan-suy-luan-logic"
section: "Dành cho Trung học cơ sở"
author: "Đinh Gia Linh (Hải Dương)"
issue: 431
month: "05"
year: 2013
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/431/02-su-dung-tinh-chat-bat-bien-de-giai-toan-suy-luan-logic/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/431/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Các bài toán suy luận logic thường được trình bày dưới dạng bài toán có lời văn, không đòi hỏi nhiều kiến thức cao cấp mà nhấn mạnh khả năng quan sát và tư duy sáng tạo. Một dạng phổ biến là cho trạng thái ban đầu cùng quy tắc biến đổi lặp lại, yêu cầu kết luận về trạng thái cuối cùng. Thay vì theo dõi toàn bộ quá trình, ta tìm một đại lượng đặc trưng không thay đổi qua mọi phép biến đổi — gọi là **bất biến**. Nhờ đó, trạng thái cuối cùng bắt buộc phải có cùng giá trị bất biến với trạng thái ban đầu.

### 1. Phương pháp giải

- Chọn đại lượng thích hợp cho trạng thái ban đầu và trạng thái kết thúc.
- Theo dõi sự biến thiên của đại lượng đó qua từng bước biến đổi để phát hiện bất biến.

Các bất biến hay gặp gồm: tính chẵn lẻ, số dư khi chia cho một số nguyên, và phép tô màu (hoặc điền số) trên bảng ô vuông.

### 2. Các thí dụ minh họa

**Thí dụ 1.** *Trên bảng có 100 số tự nhiên đầu tiên. Mỗi bước ta xóa hai số bất kì và viết thay bằng hiệu bình phương của chúng. Lặp lại quá trình này, hỏi có khi nào trên bảng chỉ còn toàn số $0$ không?*

**Lời giải.** Ta nhận xét:
- Nếu $a \vdots 3$ và $b \vdots 3$ thì $a^2 - b^2 \vdots 3$.
- Nếu $a \not\vdots 3$ và $b \not\vdots 3$ thì $a^2 - b^2 \vdots 3$ (do $a^2, b^2$ đều chia $3$ dư $1$).
- Nếu một số chia hết cho $3$, số kia không chia hết cho $3$ thì $a^2 - b^2 \not\vdots 3$.

Do đó sau mỗi bước, số lượng các số không chia hết cho $3$ trên bảng hoặc giữ nguyên, hoặc giảm đi $2$, tức là **tính chẵn lẻ** của số các số không chia hết cho $3$ là bất biến. Ban đầu có $100 - 33 = 67$ số không chia hết cho $3$ (số lẻ), nên sau mọi bước trên bảng luôn còn ít nhất một số không chia hết cho $3$. Vậy không bao giờ trên bảng gồm toàn số $0$. $\blacksquare$

**Thí dụ 2.** *Trên bảng viết $2012$ dấu $(+)$ và $2013$ dấu $(-)$. Mỗi lần xóa hai dấu bất kì rồi thay bằng dấu $(+)$ nếu chúng giống nhau, hoặc dấu $(-)$ nếu chúng khác nhau. Lặp lại cho tới khi chỉ còn một dấu. Hỏi dấu cuối cùng là $(+)$ hay $(-)$?*

**Lời giải.** Sau mỗi thao tác, số dấu $(-)$ trên bảng hoặc giữ nguyên (khi xóa một dấu $+$ và một dấu $-$), hoặc giảm đi $2$ (khi xóa hai dấu $-$). Như vậy tính chẵn lẻ của số dấu $(-)$ không đổi. Vì ban đầu có $2013$ dấu $(-)$ (số lẻ) nên đến khi còn đúng một dấu, đó phải là dấu $(-)$. $\blacksquare$

**Thí dụ 3.** *Cho dãy $100$ số nguyên dương chẵn đầu tiên $2, 4, 6, 8, \dots, 200$. Đặt tùy ý các dấu $(+)$ hoặc $(-)$ giữa các số rồi tính kết quả. Bạn Tính ra $34$, bạn Toán ra $-10$. Hỏi ai tính sai?*

**Lời giải.** Tổng ban đầu là

$$S = 2 + 4 + 6 + \dots + 200 = \frac{(2+200)\cdot 100}{2} = 10100.$$

Khi đổi dấu một số $a$ thành $-a$, tổng giảm đi $2a$. Vì mọi số $a$ đều chẵn nên $2a \vdots 4$. Mặt khác $S = 10100 \vdots 4$, nên kết quả cuối cùng luôn phải là bội của $4$ (bất biến chia hết cho $4$). Cả $34$ và $-10$ đều không chia hết cho $4$, suy ra cả hai bạn đều tính sai. $\blacksquare$

**Thí dụ 4.** *Trong dãy chữ số $13576193923\dots$, kể từ chữ số thứ năm, mỗi chữ số là chữ số hàng đơn vị của tổng bốn chữ số liền trước nó. Hỏi trong dãy có xuất hiện cụm $1234$ hay $6789$ không?*

**Lời giải.** Thay mỗi chữ số chẵn bằng $0$ và mỗi chữ số lẻ bằng $1$. Vì tổng $4$ số lẻ là số chẵn, còn tổng $3$ số lẻ và $1$ số chẵn là số lẻ, ta thu được dãy tuần hoàn theo tính chẵn lẻ:

$$111101111011110\dots$$

Trong dãy này luôn có chu kì bốn chữ số $1$ rồi một chữ số $0$. Hai cụm $1234$ và $6789$ tương ứng với mẫu $1010$ và $0101$, không thể xuất hiện trong dãy trên. $\blacksquare$

**Thí dụ 5.** *Trên bàn cờ $7 \times 7$, mỗi ô đặt một quân cờ. Cùng lúc, ta di chuyển tất cả các quân cờ sang một ô kề cạnh (ngang hoặc dọc). Có tồn tại cách chuyển sao cho sau đó mỗi ô vẫn có đúng một quân cờ không?*

**Lời giải.** Tô màu bàn cờ kiểu bàn cờ vua đen – trắng xen kẽ. Vì $7 \times 7 = 49$ lẻ nên số ô đen và số ô trắng khác nhau; giả sử số ô đen nhiều hơn số ô trắng. Khi mọi quân cờ chuyển sang ô kề cạnh, quân ở ô đen sang ô trắng và quân ở ô trắng sang ô đen. Số quân sang ô đen ít hơn số ô đen, nên chắc chắn có ít nhất một ô đen trống. Vậy khẳng định là sai. $\blacksquare$

**Thí dụ 6.** *Xét bảng $10 \times 10$. Mỗi lần tô màu $2$ ô kề nhau (cùng hàng hoặc cùng cột). Có thể tô $49$ lần để chừa lại đúng $2$ ô ở hai góc đối diện của bảng không?*

**Lời giải.** Điền các số $1$ và $2$ xen kẽ vào bảng sao cho hai ô kề nhau mang số khác nhau (xem hình). Khi đó có $50$ ô số $1$, $50$ ô số $2$, và hai ô ở hai góc đối diện mang cùng một số (cùng $1$ hoặc cùng $2$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/431/figures/fig-02-bang-10x10.svg' | relative_url }}" alt="Bảng 10x10 đánh số 1 và 2 xen kẽ">
  <figcaption>Cách đánh số bảng $10 \times 10$ trong Thí dụ 6</figcaption>
</figure>

Mỗi lần tô $2$ ô kề nhau luôn gồm $1$ ô số $1$ và $1$ ô số $2$, nên số ô chưa tô mang số $1$ luôn bằng số ô chưa tô mang số $2$. Sau $49$ lần tô, còn lại $1$ ô số $1$ và $1$ ô số $2$, do đó không thể là hai ô ở hai góc đối diện. $\blacksquare$

**Thí dụ 7.** *Cho bảng ô vuông gồm $2013$ hàng và $2012$ cột; ô ở hàng $m$, cột $n$ kí hiệu $(m,n)$. Lần đầu tô $3$ ô $(r, s), (r+1, s+1), (r+2, s+1)$ với $1 \le r \le 2011$, $1 \le s \le 2011$. Từ lần thứ hai, mỗi lần tô đúng $3$ ô chưa tô liền nhau cùng hàng hoặc cùng cột. Có thể tô kín toàn bộ bảng không?*

**Lời giải.** Điền vào mỗi hàng lần lượt các số $1, 2, \dots, 2012$ từ trái sang phải. Ở lần tô đầu tiên, tổng $3$ số tại các ô được tô là $s + (s+1) + (s+1) = 3s + 2 \equiv 2 \pmod{3}$. Từ lần thứ hai trở đi, $3$ ô liền nhau cùng hàng (ba số liên tiếp) hoặc cùng cột (ba số bằng nhau) luôn có tổng chia hết cho $3$. Vậy tổng các số trên các ô đã tô luôn chia $3$ dư $2$.

Mặt khác, tổng tất cả các số trên bảng là $2013(1 + 2 + \dots + 2012) = 2013 \cdot 2013 \cdot 1006 \vdots 3$, nên tổng các số trên các ô chưa tô luôn chia $3$ dư $1$ (bất biến). Do đó không thể tô kín toàn bộ bảng. $\blacksquare$

**Thí dụ 8.** *Có thể lát kín một sân hình vuông cạnh $3{,}5\text{ m}$ bằng các viên gạch hình chữ nhật $25\text{ cm} \times 100\text{ cm}$ không?*

**Lời giải.** Chia sân thành $14 \times 14 = 196$ ô vuông cạnh $25\text{ cm}$ và tô màu theo các đường chéo chu kì $4$ (xem hình vẽ). Mỗi viên gạch $1 \times 4$ phủ đúng $1$ ô đen và $3$ ô trắng. Tuy nhiên số ô trắng không bằng $3$ lần số ô đen (tổng số ô là $196$, nếu lát kín cần $49$ ô đen và $147$ ô trắng, trong khi cách tô trên hình cho số ô đen và ô trắng không theo tỉ lệ $1:3$, cụ thể bài viết gốc ghi $51$ ô đen và $145 \ne 51 \times 3$ ô trắng). Do đó không thể lát kín sân. $\blacksquare$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/431/figures/fig-02-san-14x14.svg' | relative_url }}" alt="Bảng 14x14 tô màu theo đường chéo">
  <figcaption>Cách chia và tô màu sân $14 \times 14$ trong Thí dụ 8</figcaption>
</figure>

### Bài tập

1. Trên bảng viết $2013$ số $1$ và $2012$ số $2$. Mỗi bước xóa hai số bất kì và thay bằng hiệu của chúng. Hỏi có lúc nào trên bảng gồm toàn số $0$ không?
2. Trong dãy $13597\dots$, bắt đầu từ chữ số thứ tư mỗi chữ số là chữ số hàng đơn vị của tổng ba chữ số đứng ngay trước nó. Hỏi dãy này có chứa cụm $1234$ hay $5678$ không?
3. Có $2013$ tách trà đặt ngửa trên bàn. Mỗi lần lật ngược đúng $210$ tách. Hỏi sau một số lần có thể làm tất cả các tách đều úp xuống không? Trả lời tương tự khi có $2012$ tách.
4. Cho bảng $2013 \times 2013$ điền các số từ $1$ đến $2013$ sao cho các số trên mỗi cột đôi một khác nhau và bảng đối xứng qua đường chéo chính. Chứng minh rằng các số trên đường chéo chính đôi một khác nhau.
5. Có thể lát kín hình vuông $10 \times 10$ bằng các miếng bìa hình thang cân đáy nhỏ bằng $1$, đáy lớn bằng $3$ và góc ở đáy bằng $45^\circ$ hay không?
