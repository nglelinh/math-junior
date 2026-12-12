---
layout: thtt_article
title: "Chuyển phương trình vô tỉ về hệ phương trình hữu tỉ"
slug: "02-chuyen-phuong-trinh-vo-ti-ve-he-phuong-trinh-huu-ti"
section: "Dành cho Trung học cơ sở"
author: "Trần Văn Hinh (GV THCS Nam Giang, Nam Trực, Nam Định)"
issue: 321
month: "03"
year: 2004
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/321/02-chuyen-phuong-trinh-vo-ti-ve-he-phuong-trinh-huu-ti/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Với mỗi phương trình (PT) vô tỉ có thể có nhiều cách giải khác nhau. Một số phương trình nếu nâng lên lũy thừa để làm mất căn thức thì thường dẫn đến một PT bậc cao rất khó tìm nghiệm. Trong bài viết này trình bày cách giải một số phương trình vô tỉ nhờ việc đặt các ẩn phụ để chuyển PT vô tỉ về hệ phương trình hữu tỉ. Chú ý rằng việc đầu tiên giải PT vô tỉ là tìm tập xác định (TXĐ).

**Bài 1.** Giải phương trình:
$$\sqrt{25 - x^2} - \sqrt{10 - x^2} = 3 \qquad (1)$$

*Lời giải.* TXĐ: $-\sqrt{10} \le x \le \sqrt{10}$.

Đặt: $\sqrt{25 - x^2} = a$ và $\sqrt{10 - x^2} = b$ ($a, b \ge 0$).

Theo PT $(1)$ có $a - b = 3$.

Nếu bình phương mỗi căn thức rồi lấy hiệu để khử ẩn thì ta được PT mới đối với hai ẩn phụ:
$$a^2 - b^2 = (\sqrt{25 - x^2})^2 - (\sqrt{10 - x^2})^2 = 15.$$

Việc giải PT $(1)$ chuyển về giải hệ PT hữu tỉ sau:
$$\begin{cases} a - b = 3 \\ a^2 - b^2 = 15 \end{cases} \qquad (2)$$

Giải hệ này ta được $a = 4, b = 1$.

Từ đây suy ra $x_1 = 3, x_2 = -3$.

Bài toán trên nếu giải bằng cách bình phương hai vế sau khi đặt các điều kiện thì lời giải khá khó khăn vì ta gặp phải PT bậc 4 không quy về được bậc 2.

Cách đặt hai ẩn phụ dẫn đến việc phát hiện ra phương trình mới $(2)$ mà kết hợp với PT $(1)$ sau khi đặt ẩn phụ thì việc giải hệ PT mới không phức tạp.

**Bài 3.** *(Nguyên văn đánh số từ Bài 1 sang Bài 3)* Giải phương trình:
$$\sqrt[3]{1 + \sqrt{x}} + \sqrt[3]{1 - \sqrt{x}} = 2 \qquad (3)$$

*Lời giải.* TXĐ: $x \ge 0$.

Đặt $\sqrt[3]{1 + \sqrt{x}} = a$ và $\sqrt[3]{1 - \sqrt{x}} = b$.

Theo PT $(3)$ thì $a + b = 2$.

Nhưng ta lại có PT mới liên hệ giữa hai ẩn phụ là $a^3 + b^3 = (\sqrt[3]{1 + \sqrt{x}})^3 + (\sqrt[3]{1 - \sqrt{x}})^3 = 2$.

Việc giải PT $(3)$ chuyển về giải hệ PT:
$$\begin{cases} a + b = 2 \\ a^3 + b^3 = 2. \end{cases}$$
*(Lưu ý: bản in trên báo ghi nhầm dòng đầu là $a + b = 1$, đúng phải là $a + b = 2$).*

Giải hệ PT này được $a = b = 1$.

Từ đó suy ra $\sqrt{x} = 0 \Leftrightarrow x = 0$.

**Bài 4.** Giải phương trình:
$$\sqrt[4]{97 - x} + \sqrt[4]{x} = 5 \qquad (4)$$

*Lời giải.* TXĐ: $0 \le x \le 97$.

Đặt $\sqrt[4]{97 - x} = a$ và $\sqrt[4]{x} = b$ ($a, b \ge 0$).

Theo PT $(4)$ thì: $a + b = 5$.

Mà ta lại có:
$$a^4 + b^4 = (\sqrt[4]{97 - x})^4 + (\sqrt[4]{x})^4 = 97.$$

Ta chuyển về giải hệ PT:
$$\begin{cases} a + b = 5 \\ a^4 + b^4 = 97. \end{cases}$$

Giải hệ PT này được $a = 3, b = 2$ và $a = 2, b = 3$.

Từ đó suy ra $x_1 = 81, x_2 = 16$.

Đặc biệt hơn nữa nếu gặp phương trình vô tỉ chứa các căn thức có bậc khác nhau thì cách giải trên khi áp dụng sẽ tỏ ra càng hiệu quả hơn như ở bài tập dưới đây.

**Bài 5.** Giải phương trình:
$$\sqrt[3]{2 - x} + \sqrt{x - 1} = 1.$$

*Lời giải.* TXĐ: $x \ge 1$.

Đặt $\sqrt[3]{2 - x} = a$ và $\sqrt{x - 1} = b$ ($b \ge 0$).

Theo phương trình đã cho thì $a + b = 1$.

Nhưng ta lại thấy:
$$a^3 + b^2 = (\sqrt[3]{2 - x})^3 + (\sqrt{x - 1})^2 = 1.$$

Chuyển về giải hệ PT:
$$\begin{cases} a + b = 1 \\ a^3 + b^2 = 1. \end{cases}$$

Giải hệ PT này được các nghiệm là:
$$\begin{cases} a = 0 \\ b = 1, \end{cases} \quad \begin{cases} a = 1 \\ b = 0, \end{cases} \quad \begin{cases} a = -2 \\ b = 3. \end{cases}$$

Từ đó có các nghiệm là: $x_1 = 2, x_2 = 1, x_3 = 10$.

Từ các bài toán trên chắc hẳn các bạn cũng đã phần nào hình dung được những bài toán tổng quát tương ứng và cách giải chúng. Bạn hãy luyện tập giải các phương trình sau dựa vào phương pháp giải trên.

1. $\sqrt{10 - 2x} - \sqrt{2x + 3} = 1$
2. $\sqrt{48 - x^3} + \sqrt{35 - x^3} = 13$
3. $\sqrt[5]{32 - x^2} - \sqrt[5]{1 - x^2} = 4$
4. $\sqrt[3]{x - 1} + 3 = \sqrt[4]{82 - x}$
5. $\sqrt{x} + \sqrt[4]{20 - x} = 4$
6. $x + \sqrt{17 - x^2} + x\sqrt{17 - x^2} = 9$
7. $x^3 + 1 = 2\sqrt[3]{2x - 1}$

### Đọc lại cho đúng

Trong THTT số 320 (2/2004) ở trang 1 cột trái dòng 5 dưới lên có in sót mấy chữ, xin đọc lại như sau: "... mà với $n$ lẻ thì $x_1^n - 1 < S_n = x_1^n + x_2^n < x_1^n$ nên $[x_1^n] = S_n$".

Thành thật xin lỗi tác giả và bạn đọc.
