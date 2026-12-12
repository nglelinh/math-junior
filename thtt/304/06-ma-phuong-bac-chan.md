---
layout: thtt_article
title: "Ma phương bậc chẵn"
slug: "06-ma-phuong-bac-chan"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Xuân Huy (Viện Công nghệ thông tin)"
issue: 304
month: "10"
year: 2002
magazine_pages: "8–9"
pages: "8–9"
lang: vi
permalink: /thtt/304/06-ma-phuong-bac-chan/
---

Ma phương là bảng số hình vuông trong đó mỗi hàng, mỗi cột và mỗi đường chéo đều cùng thỏa mãn một số tính chất nào đó. Các nhà thiên văn cổ Trung Hoa cho rằng mỗi tinh tú trên bầu trời đều ứng với một ma phương. Nhiều nhà toán học cổ Ai Cập, Ấn Độ và sau này các nhà toán học Phương Tây đã phát hiện ra những tính chất khá lí thú của các loại ma phương.

Trong THTT số 260 (2/1999) tác giả Nguyễn Danh Ninh đã giới thiệu về ma phương bậc lẻ. Sau đó, trong THTT số 264 (6/1999) tác giả Nguyễn Văn Thiêm đã giới thiệu đôi nét về ma phương bậc chẵn cấp $8$. Bài này sẽ cung cấp cho các bạn một cách xây dựng các ma phương bậc chẵn tổng quát. Bạn nào say mê lập trình sẽ có thể cài đặt các thuật toán sinh tự động các ma phương bậc tùy ý.

Ma phương bậc $n$ là một bảng số hình vuông, kích thước $n \times n$ ô, chứa $n^2$ số sao cho tổng các số trên mỗi hàng, trên mỗi cột và trên mỗi đường chéo đều bằng nhau. Tổng này được gọi là *đặc số* của ma phương.

Ta dễ dàng tính được đặc số của ma phương $M_n$ bậc $n$ chứa các số từ $1$ đến $n^2$ như sau:
$$n \cdot S_n = 1 + 2 + \dots + n^2 \implies S_n = \frac{n(n^2 + 1)}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/304/figures/fig-ma-phuong-lo-shu-m4.svg' | relative_url }}" alt="Ma phương bậc 3 cổ đại và ma phương M4">
  <figcaption>Ma phương bậc 3 (đặc số $S_3 = 15$) và Ma phương $M_4$ (đặc số $S_4 = 34$).</figcaption>
</figure>

Nếu ma phương $M_n(a, d)$ bậc $n$ chứa $n^2$ số hạng liên tiếp của một cấp số cộng $a + d,\; a + 2d, \dots, a + n^2d$ thì đặc số của ma phương này là:
$$S_n = \frac{na + n(n^2 + 1)d}{2}.$$
Nói riêng $M_n(0, 1)$ viết gọn là $M_n$.

Ngoài bậc $n = 2$, với mỗi số tự nhiên $n \ge 1$ đều tồn tại ma phương với nhiều cách bố trí khác nhau của cùng $n^2$ số.

Để xây dựng ma phương $M_n(a, d)$ bậc chẵn $n = 2k$ ta có thể thực hiện $5$ bước sau:

- **Bước 1.** Vẽ bảng hình vuông $M$ gồm $n \times n$ ô.
- **Bước 2. Tạo mẫu:** Đặt $k = [n/2]$, trong đó $[x]$ là phần nguyên của số $x$, nghĩa là $[x] \le x < [x] + 1$. Ta viết vào $k$ ô đầu tiên bên trái thuộc hàng thứ nhất của bảng các kí tự `T`, `D`, `N`, `B` phục vụ cho việc đổi chỗ các số trong bảng, trong đó kí tự `T`, `D`, `N` theo thứ tự biểu thị phép đối xứng qua tâm, qua trục dọc, qua trục ngang, còn kí tự `B` là giữ nguyên số trong ô. Các ô này được gọi là *các ô mẫu*. Việc tạo $k$ ô mẫu của hàng thứ nhất được thực hiện theo $3$ bước như sau:
  - **2.1.** Viết liên tiếp $d = [k/2]$ kí tự `T` cho các ô đầu tiên bên trái.
  - **2.2.** Nếu $k$ lẻ viết thêm kí tự `D` và `N` cho $2$ ô tiếp theo.
  - **2.3.** Điền thêm các kí tự `B` cho đủ $k$ ô bên trái.
  - *Thí dụ:*
    - Với $n = 4$ ta có $k = [4/2] = 2$ (chẵn), $d = [2/2] = 1$, do đó $2$ ô bên trái hàng đầu tiên được điền các kí tự `T, B`.
    - Với $n = 6$ ta có $k = [6/2] = 3$ (lẻ), $d = [3/2] = 1$, do đó $3$ ô bên trái hàng đầu tiên được điền các kí tự `T, D, N`.
    - Với $n = 18$ ta có $k = [18/2] = 9$ (lẻ), $d = [9/2] = 4$, do đó $9$ ô bên trái hàng đầu tiên được điền các kí tự `T, T, T, T, D, N, B, B, B`.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/304/figures/fig-ma-phuong-mau.svg' | relative_url }}" alt="Tạo mẫu, thác triển cho ma phương bậc 4, 6 và khởi trị M4">
  <figcaption>Tạo mẫu và thác triển cho ma phương bậc 4, bậc 6 và bảng khởi trị cho ma phương $M_4$.</figcaption>
</figure>

- **Bước 3. Thác triển mẫu:** Điền tiếp cho đủ $k \times k$ ô ở $k$ hàng góc trên bên trái của bảng, mỗi hàng $k$ phần tử bằng cách sau: Giả sử hàng thứ $i$ ($i = 1, 2, \dots, k - 1$) có các phần tử $a_1, a_2, \dots, a_{k-1}, a_k$, ta sao chép $k$ phần tử đó xuống hàng thứ $i + 1$ bằng cách: các phần tử $a_1, a_2, \dots, a_{k-1}$ được dịch chuyển sang phải $1$ ô, còn $a_k$ đặt ở ô đầu trái, nghĩa là $a_k, a_1, a_2, \dots, a_{k-1}$.
- **Bước 4. Khởi trị:** Điền các số từ $a + d$ đến $a + n^2d$ vào bảng theo trật tự từ trên xuống dưới rồi từ trái sang phải.
- **Bước 5. Thực hiện các phép đối xứng:** Thực hiện các phép đối xứng trên các phần tử $a[i, j]$ ở hàng thứ $i$, cột thứ $j$ ($1 \le i, j \le n$) của $M_n(a, d)$ mà ở đó có chứa các kí tự `T`, `D` và `N` như sau:
  - `T` — thực hiện phép đối xứng tâm: Đổi chỗ $2$ phần tử $a[i, j]$ và $a[n - i + 1, n - j + 1]$, chúng đối xứng nhau qua tâm của bảng $M$.
  - `D` — thực hiện phép đối xứng theo trục dọc: Đổi chỗ $2$ phần tử $a[i, j]$ và $a[i, n - j + 1]$, chúng đối xứng nhau qua trục dọc của bảng $M$.
  - `N` — thực hiện phép đối xứng theo trục ngang: Đổi chỗ $2$ phần tử $a[i, j]$ và $a[n - i + 1, j]$, chúng đối xứng nhau qua trục ngang của bảng $M$.

Sau khi thực hiện các phép `T`, `D`, `N` theo bảng thác triển mẫu và giữ nguyên số trong ô có kí tự `B`, ta nhận được một ma phương $M_n(a, d)$ bậc chẵn $n = 2k$.
