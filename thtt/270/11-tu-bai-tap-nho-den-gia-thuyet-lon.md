---
layout: thtt_article
title: "Từ bài tập nhỏ đến giả thuyết lớn"
slug: "11-tu-bai-tap-nho-den-gia-thuyet-lon"
section: "Lịch sử toán học"
author: "Hà Huy Khoái (Viện Toán học)"
issue: 270
month: "12"
year: 1999
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/270/11-tu-bai-tap-nho-den-gia-thuyet-lon/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/270/photos/banner-lich-su-toan-hoc.webp' | relative_url }}" alt="Chuyên mục Lịch sử toán học">
</figure>

Trong toán học, người ta thường nhắc đến các "giả thuyết" — những phán đoán chưa có ai chứng minh hay bác bỏ được. Nhiều giả thuyết lớn (chẳng hạn "giả thuyết Fermat", quen gọi là Định lí lớn Fermat) có khi đòi hỏi hàng trăm năm để giải quyết và chính quá trình tìm lời giải đã sáng tạo ra nhiều công cụ, thậm chí cả những ngành toán học mới.

Tuy vậy, ranh giới giữa một bài tập phổ thông dễ với một giả thuyết lớn chưa có lời giải đôi khi lại rất mong manh. Bài viết giới thiệu một số ví dụ tiêu biểu minh họa ranh giới đó — mọi bài tập nêu dưới đây đều ở mức độ không quá khó, còn các giả thuyết đi kèm đều là những bài toán mở nổi tiếng của toán học.

## 1. Giả thuyết Collatz (Côlat)

Phép lặp đóng vai trò quan trọng trong toán học, tin học và vật lí. Với số nguyên dương $n$, đặt:
$$T(n) = \begin{cases} \dfrac{n}{2} & \text{nếu } n \text{ chẵn,} \\[6pt] \dfrac{3n + 1}{2} & \text{nếu } n \text{ lẻ.} \end{cases}$$
Xét dãy lặp $T(n),\; T(T(n)),\; T(T(T(n))),\dots \quad (*)$.

**Bài tập 1.** Với các số có dạng $n = \dfrac{2^k - 1}{2}$ *(lưu ý: để $n$ nguyên dương, bản in gốc ghi $n = (2^k - 1)/2$; với phép lặp tương ứng dạng $2^k$ hoặc $n = \frac{2^{2k}-1}{3}$ tùy cách phát biểu)*, trong đó $k$ lấy các giá trị nguyên dương, từ một lúc nào đó dãy lặp $(*)$ nói trên chỉ gồm các số $1, 2, 1, 2, \dots$

**Bài tập 2.** Hãy xác định thêm những lớp số tự nhiên $n$ khác dạng ở Bài tập 1 mà kết luận của Bài tập 1 vẫn còn đúng.

**Giả thuyết:** *Với mọi số nguyên dương $n$ tùy ý, từ một lúc nào đó, dãy lặp $(*)$ chỉ gồm các số $1, 2, 1, 2, \dots$*

## 2. Tính vô hạn của tập hợp các số nguyên tố

Từ thời cổ đại, người ta đã biết tập hợp các số nguyên tố là vô hạn với nhiều cách chứng minh khác nhau.

**Bài tập 3.** Chứng minh rằng tập hợp các số nguyên tố là vô hạn.

Trong lí thuyết và ứng dụng, người ta còn quan tâm liệu có vô hạn số nguyên tố thuộc một dạng đại số cho trước hay không (với $n$ là số nguyên dương):

**Bài tập 4.** Chứng minh rằng tập hợp các số nguyên tố dạng $4n + 3$ là vô hạn.

**Bài tập 5.** Tìm tất cả các số nguyên tố dạng $n^3 + 1$.

Bài tập 5 không khó ngay cả với học sinh THCS, nhưng câu hỏi tương tự bậc hai lại vẫn chưa có lời giải đáp:

**Giả thuyết:** *Tập hợp các số nguyên tố dạng $n^2 + 1$ là vô hạn.*

## 3. Giả thuyết Goldbach (Gônbach)

Biểu diễn một số nguyên dưới dạng tổng các số đặc biệt luôn là chủ đề hấp dẫn. Dễ nhất theo hướng này là:

**Bài tập 6.** Chứng minh rằng mỗi số nguyên lớn hơn $11$ đều có thể viết dưới dạng tổng của hai hợp số.

Thế nhưng thay "hợp số" bằng "số nguyên tố" ta lại gặp ngay một trong những giả thuyết nổi tiếng nhất toán học:

**Giả thuyết Goldbach:** *Mọi số nguyên dương chẵn lớn hơn $2$ đều có thể viết dưới dạng tổng của hai số nguyên tố.*

Giả thuyết này được C. Goldbach phát biểu trong thư gửi Euler (Ơle) năm $1742$. Người ta đã kiểm tra thấy giả thuyết đúng với mọi số nguyên chẵn không quá $1\,000\,000$ (thậm chí thường có nhiều cách biểu diễn), nhưng trường hợp tổng quát vẫn còn bỏ ngỏ.

## 4. "Sinh ba" rất ít, phải chăng "sinh đôi" lại rất nhiều?

Các số nguyên tố có thể nằm cách xa nhau tùy ý:

**Bài tập 7.** Cho trước số nguyên dương $n$ tùy ý. Chứng minh rằng tồn tại $n$ số tự nhiên liên tiếp mà mỗi một trong chúng đều là hợp số.

Ngược lại, các số nguyên tố cũng có thể rất gần nhau. Cặp $(2, 3)$ là cặp số nguyên dương liên tiếp duy nhất cùng là số nguyên tố. Cặp $(p, q)$ gọi là *cặp số nguyên tố sinh đôi* nếu cả hai đều nguyên tố và $q = p + 2$. Bộ ba $(p, q, r)$ gọi là *bộ số nguyên tố sinh ba* nếu cả ba đều nguyên tố và $q = p + 2,\; r = q + 2$.

**Bài tập 8.** Tìm tất cả các bộ số nguyên tố sinh ba.

Còn với số nguyên tố sinh đôi, ta lại gặp một giả thuyết lớn:

**Giả thuyết:** *Tồn tại vô hạn cặp số nguyên tố sinh đôi.*

Tuy vậy, vẫn có thể viết công thức tường minh đếm số cặp số nguyên tố sinh đôi không vượt quá $x$:

**Bài tập 9.** Kí hiệu $\pi_2(x)$ là số các cặp số nguyên tố sinh đôi $(p, q)$ với $q \le x$. Chứng minh rằng khi $x \ge 7$ ta có:
$$\pi_2(x) = 2 + \sum_{7 \le n \le x} \sin\left\{\frac{\pi}{2}\cdot (n + 2)\left[\frac{n!}{n + 2}\right]\right\} \times \sin\left\{\frac{\pi}{2}\cdot n\cdot\left[\frac{(n - 2)!}{n}\right]\right\},$$
trong đó $[x]$ là kí hiệu phần nguyên của số $x$.

## 5. Số hoàn hảo của những người Hy Lạp cổ đại

Người Hy Lạp cổ đại rất thích thú với các *số hoàn hảo* — những số nguyên dương bằng tổng các ước số dương thực sự của nó (chẳng hạn $6 = 1 + 2 + 3$, $28 = 1 + 2 + 4 + 7 + 14$). Họ đã tìm được đặc trưng của mọi số hoàn hảo chẵn:

**Bài tập 10.** Một số dương chẵn $n$ là số hoàn hảo khi và chỉ khi
$$n = 2^{m - 1}(2^m - 1),$$
trong đó $m$ là số nguyên dương sao cho $2^m - 1$ là số nguyên tố.

Ngày nay Bài tập 10 là bài toán quen thuộc ở bậc phổ thông, nhưng hai giả thuyết đi liền sau nó vẫn chưa được giải quyết:

**Giả thuyết:** *Không tồn tại số hoàn hảo lẻ.*

Các số nguyên tố dạng $2^m - 1$ gọi là *số nguyên tố Mersenne (Mecxsen)* — chúng có vai trò quan trọng cả trong lí thuyết số lẫn ứng dụng mật mã khóa công khai. Cho đến nay người ta vẫn chưa biết có hữu hạn hay vô hạn số nguyên tố Mersenne:

**Giả thuyết:** *Tồn tại vô hạn số nguyên tố Mersenne.*

Khi đọc bài này, các bạn hãy thử giải các bài tập đã nêu và tập thói quen đặt câu hỏi mở rộng, vì ngay cả những giả thuyết lớn của toán học đôi khi cũng bắt nguồn từ sự kéo dài của một bài tập nhỏ.
