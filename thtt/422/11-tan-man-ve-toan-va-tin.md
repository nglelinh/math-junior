---
layout: thtt_article
title: "Tản mạn về Toán và Tin (Tiếp theo kì trước)"
slug: "11-tan-man-ve-toan-va-tin"
section: "Tin học"
author: "Nguyễn Xuân Huy (Viện Công nghệ Thông tin)"
issue: 422
month: "08"
year: 2012
magazine_pages: "28–31"
pages: "28–31"
lang: vi
permalink: /thtt/422/11-tan-man-ve-toan-va-tin/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/422/photos/header-tin-hoc.webp' | relative_url }}" alt="Tin học — Tản mạn về Toán và Tin">
</figure>

## Thuật toán Bresenham

Giả sử $n \ge m$ và ta xét đường thẳng tỉ lệ $x : y = m : n$. Cho $y$ chạy từ $1$ đến $n$ và tính dần $x = y \cdot \dfrac{m}{n}$. Ta có thể hình dung một chiếc cốc rỗng dung lượng $n$ thìa nước đặt trên đĩa lót hứng nước tràn. Mỗi khi tăng $y$ thêm $1$ đơn vị, ta tăng biến đếm $d$ (số ô bị cắt) thêm $1$, ghi nhận ô $(x, y)$ bị cắt và đổ thêm $m$ thìa nước vào cốc:

- Nếu cốc bị tràn: (1) tăng $x$ thêm $1$; (2) tăng $d$ thêm $1$; (3) ghi nhận ô $(x, y)$ bị cắt; (4) đổ cốc đầy nước đi; (5) đổ phần nước tràn ở đĩa lót vào lại cốc.
- Nếu cốc vừa đầy: chỉ cần thực hiện thao tác (4).

Về bản chất số học, khi cộng dồn các phân số $\dfrac{m}{n}$ cùng mẫu $n$, ta chỉ cần cộng dồn tử số vào biến nguyên $t$:

- Khi $t < n$: $x$ chưa vượt thêm một đơn vị, chỉ có $1$ ô bị cắt.
- Khi $t = n$: $x$ vừa chạm ngưỡng nguyên, vẫn chỉ có $1$ ô bị cắt, đặt lại $t = 0$.
- Khi $t > n$: $x$ vượt ngưỡng nguyên nên cắt thêm $1$ ô phía trên, và giảm $t$ đi $n$.

## Định lí ngắn nhất?

Số nguyên tố có dạng $2^p - 1$ (với $p$ nguyên tố) được gọi là **số nguyên tố Mersenne** (chẳng hạn $3 = 2^2 - 1$, $7 = 2^3 - 1$, $127 = 2^7 - 1$). Bốn câu hỏi tự nhiên được đặt ra:

- **(Q1)** Tại sao chỉ xét $2^p - 1$ mà không xét $a^p - 1$ với $a$ bất kì?
- **(Q2)** Nếu $p$ nguyên tố thì $2^p - 1$ có nhất thiết là số nguyên tố không?
- **(Q3)** Nếu $p$ là hợp số thì $2^p - 1$ là số nguyên tố hay hợp số?
- **(Q4)** Có vô hạn số nguyên tố Mersenne hay không?

**Mệnh đề 3** *(trả lời Q1).* *Nếu $a, p \in \mathbb{N}$ và $a^p - 1$ là số nguyên tố thì $a = 2$ hoặc $p = 1$.*

*Chứng minh:* Vì $a^p - 1 \;\vdots\; (a - 1)$ mà $a^p - 1$ nguyên tố nên $a - 1 \in \{1, a^p - 1\}$, suy ra $a = 2$ hoặc $p = 1$. $\blacksquare$

**Mệnh đề 4** *(trả lời Q3).* *Nếu $2^p - 1$ là số nguyên tố thì $p$ là số nguyên tố.*

*Chứng minh:* Nếu $p = ab$ với $a, b > 1$ thì $2^p - 1 = (2^a)^b - 1$ nguyên tố trong khi $2^a > 2$ và $b > 1$, mâu thuẫn với Mệnh đề 3. $\blacksquare$

Ví dụ: $2^4 - 1 = 15 = 3 \times 5$, $2^5 - 1 = 31$ (nguyên tố), $2^6 - 1 = 63 = 3 \times 21$. Đối với Q2, với $p = 2, 3, 5, 7$ thì $2^p - 1$ nguyên tố, nhưng với $p = 11$ thì $2^{11} - 1 = 2047 = 23 \times 89$ là hợp số. Riêng Q4 đến nay vẫn là bài toán mở.

Sau khi khảo sát $18$ số nguyên tố đầu tiên ($2, 3, \dots, 61$), câu hỏi liệu $2^{67} - 1$ có phải số nguyên tố Mersenne hay không đã bỏ ngỏ gần 300 năm. Năm 1903, tại phiên họp toàn thể của Hội Toán học Mỹ, Frank Nelson Cole lặng lẽ lên bảng viết một phép tính không kèm lời giải thích nào:

**Mệnh đề 5 (Cole, 1903).**

$$2^{67} - 1 = 147573952589676412927 = 193707721 \times 761838257287.$$

Cả hội trường đã vỗ tay vang dội trước "chứng minh không lời" ngắn nhất lịch sử này — thành quả từ tất cả các ngày Chủ nhật suốt ba năm làm việc bền bỉ của Cole.

Về bài toán kiểm tra tính nguyên tố, thay vì phép chia thử truyền thống đến $\sqrt{n}$ vốn quá chậm với số hàng trăm chữ số, ngày 08/08/2002 ba nhà toán học Ấn Độ **Manindra Agrawal, Neeraj Kayal và Nitin Saxena** đã công bố thuật toán **AKS** kiểm tra tính nguyên tố trong thời gian đa thức.

## Diện tích và bài toán Cửa sập

*Bài toán:* Một mảnh đất hình chữ nhật có diện tích $s = 729221\text{ m}^2$. Tính chu vi mảnh đất biết hai cạnh $d, r$ là các số nguyên lớn hơn $1\text{ m}$.

Bằng cách thử chia $s$ cho $r = 2, 3, \dots$ ta tìm được $r$ và $d$, từ đó suy ra chu vi $c = 2(d + r)$. Tuy nhiên, nếu $d$ và $r$ là hai số nguyên tố cỡ $100$ chữ số, phép nhân $s = dr$ rất nhanh nhưng chiều ngược lại — phân tích $s$ thành tích hai thừa số nguyên tố — cực kì khó (ngay cả với $100$ phép chia mỗi giây cũng cần khoảng $10^{70}$ tỉ năm). Những bài toán "dễ xuôi, khó ngược" như vậy gọi là **bài toán Cửa sập (hàm một chiều)**, làm nền tảng cho mật mã khóa công khai (mã hóa thông tin, giao dịch điện tử). Lưu ý rằng thuật toán AKS giúp kiểm tra nhanh tính nguyên tố nhưng không giúp phân tích nhanh một hợp số ra thừa số nguyên tố.

## Tồn tại nhưng không tìm được?

Xét câu tiếng Việt: *"Số tự nhiên nhỏ nhất được mô tả bằng không dưới mười sáu từ Việt."* (quy ước mỗi từ đơn rời nhau tính là một từ). Nếu tồn tại số $x$ như vậy, ta lại thấy chính câu mô tả trên chỉ gồm $15$ từ tiếng Việt mà đã xác định duy nhất $x$ — dẫn tới nghịch lí!

## Tin rất cần Toán — Bài toán Bộ bài

*Đề bài:* Trên bàn có $n - 1$ quân bài đánh số $1, 2, \dots, n - 1$ ($3 \le n \le 10^9$). Trọng tài cho bạn cầm $k$ quân bài trên tay và đưa ra một số tự nhiên $s$. Bạn cần thực hiện ít nhất $m$ thao tác thuộc hai loại: lấy thêm quân $u$ từ bàn ($+u$) hoặc bỏ bớt quân $v$ trên tay ($-v$), sao cho tổng mã số $t$ các quân trên tay cuối cùng thỏa mãn:

$$t \equiv s \pmod n \qquad (1)$$

*Ví dụ:* Với $n = 8, s = 22$, trên tay có $\{2, 3, 6\}$. Bỏ quân $2$ ($-2$) và lấy quân $5$ ($+5$) thì $t = 3 + 6 + 5 = 14 \equiv 22 \pmod 8$ (2 thao tác).

### Thuật toán (luôn đạt được với $m \le 2$)

Gọi $t$ là tổng ban đầu trên tay. Giả sử $t \ge s$, đặt $b = (t - s) \bmod n$ (trường hợp $t < s$ quy về giảm $t$ đi $n - (s - t)$ theo modulo $n$):

1. Nếu $b = 0$: (1) đã thỏa mãn, $m = 0$.
2. Nếu quân $b$ đang trên tay: bỏ quân $b$ ($-b$), $m = 1$.
3. Nếu quân $n - b$ đang trên bàn: lấy quân $n - b$ ($+(n-b)$), $m = 1$.
4. Ngược lại ($b > 0$, quân $b$ ở trên bàn và quân $n - b$ ở trên tay): chọn số nguyên dương $k$ nhỏ nhất sao cho quân $u \equiv kb \pmod n$ nằm trên tay. Khi đó $v \equiv (k - 1)b \pmod n$ nằm trên bàn và $u - v \equiv b \pmod n$. Chỉ cần bỏ $u$ ($-u$) và lấy $v$ ($+v$), tổng giảm đúng $b \pmod n$ với $m = 2$.

Để chứng minh luôn tồn tại $k > 1$ như vậy, ta dùng định lí cổ điển của Diophantus:

**Định lí 1 (Diophantus).** *Xét phương trình đồng dư $ax \equiv b \pmod n$ ($a, b, n \in \mathbb{N}, n > 0$) và đặt $d = \gcd(a, n)$.*
- a) *Nếu $d \nmid b$ thì phương trình vô nghiệm.*
- b) *Nếu $b = cd$ thì phương trình có đúng $d$ nghiệm trong $\mathbb{Z}_n = \{0, 1, \dots, n - 1\}$, có dạng $x + k\dfrac{n}{d} \pmod n$ với $k = 0, 1, \dots, d - 1$.*

*Chứng minh & áp dụng:* Nếu $x$ là nghiệm thì $ax - kn = b$ nên $d \mid b$. Ngược lại, với mọi $k \in \{0, \dots, d - 1\}$, đặt $v = an/d$ chia hết cho $n$ thì $a(x + k\frac{n}{d}) \equiv ax + kv \equiv b \pmod n$. Trở lại tình huống 4: vì $b$ trên bàn còn $n - b$ trên tay nên $b \ne n - b$. Xét phương trình $bx \equiv n - b \pmod n$ (2). Đặt $d = \gcd(b, n)$ thì $d = \gcd(b, n - b) \mid (n - b)$, nên (2) có nghiệm. Gọi $k$ là nghiệm nguyên dương nhỏ nhất của (2); vì $b \ne n - b$ nên $k > 1$. $\blacksquare$

## Hai người bạn thân thiết

Trong một hội nghị giảng dạy Toán học quốc tế, một diễn giả trình bày bài toán quen thuộc: *"Chứng minh rằng nếu tam giác có hai góc bằng nhau thì hai cạnh đối diện bằng nhau"*, rồi công bố lời giải ở Bảng C — do chính hệ thống chứng minh tự động trên máy tính mà ông lập trình tìm ra. Thay vì kẻ đường phụ $AH$ như cách kinh điển (Bảng B), máy tính so sánh trực tiếp hai tam giác $\triangle ABC$ và $\triangle ACB$ có sẵn trên hình!

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/422/figures/11-bang-a-tam-giac-can.svg' | relative_url }}" alt="Bảng A — Giả thiết và kết luận bài toán tam giác cân">
  <figcaption>Bảng A. Giả thiết &amp; kết luận</figcaption>
</figure>

| Bảng B. Chứng minh kinh điển | Bảng C. Chứng minh của máy tính |
| :--- | :--- |
| Xét $\triangle AHB$ và $\triangle AHC$ (kẻ đường cao $AH$):<br>$\widehat{AHB} = \widehat{AHC} = 90^\circ$<br>$AH$ là cạnh chung<br>$\widehat{BAH} = \widehat{CAH} = 90^\circ - \alpha$<br>$\Rightarrow \triangle AHB = \triangle AHC$ (g.c.g) $\Rightarrow AB = AC$. | Xét $\triangle ABC$ và $\triangle ACB$:<br>$\widehat{ABC} = \widehat{ACB}$ (gt)<br>$BC = CB$ (cạnh chung)<br>$\widehat{ACB} = \widehat{ABC}$ (gt)<br>$\Rightarrow \triangle ABC = \triangle ACB$ (g.c.g) $\Rightarrow AB = AC$. |

Sự kết hợp giữa Toán học và Tin học mở ra nhiều phát hiện thú vị vượt xa hình dung thông thường.
