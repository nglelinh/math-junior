---
layout: thtt_article
title: "Tính xác suất theo phương pháp đếm lọc không gian mẫu"
slug: "tinh-xac-suat-theo-phuong-phap-dem-loc-khong-gian-mau"
section: "Diễn đàn dạy học Toán"
author: "Nguyễn Văn Nho (GV THPT Nguyễn Duy Trinh, Nghệ An)"
issue: 589
month: 7
year: 2026
magazine_pages: "16–19"
pages: "16–19"
lang: vi
permalink: /thtt/589/tinh-xac-suat-theo-phuong-phap-dem-loc-khong-gian-mau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/589/photos/sec-diendan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học Toán">
</figure>

Trong dạy học xác suất ở phổ thông, nhiều học sinh còn gặp khó khăn khi vận dụng các công thức vào những bài toán có điều kiện phức tạp. Một cách tiếp cận hiệu quả là tổ chức không gian mẫu theo hướng "đếm – lọc", giúp kiểm soát các khả năng một cách rõ ràng và có hệ thống. Phương pháp này làm nổi bật bản chất của xác suất thông qua việc đếm trực tiếp các trường hợp thuận lợi. Đồng thời, nó góp phần rèn luyện tư duy tổ hợp và năng lực phân tích bài toán. Bài viết giới thiệu cách tính xác suất theo hướng đếm lọc không gian mẫu qua một số tình huống tiêu biểu.

## 1. Hình thành tư duy đếm và phân tích điều kiện (khối 10)

**Tình huống dạy học:** Một hộp chứa $5$ thẻ được đánh số từ $1$ đến $5$. Rút đồng thời $2$ thẻ.

**Yêu cầu:** Xác định xác suất để tổng hai số trên các thẻ được rút ra là số chẵn.

*Hướng dẫn giải theo hướng tiếp cận bản chất:*
- Không gian mẫu gồm các cặp số khác nhau chọn từ $\{1, 2, 3, 4, 5\}$; có $10$ trường hợp.
- Phân tích điều kiện: tổng là số chẵn khi hai số cùng chẵn hoặc cùng lẻ.
- Lọc không gian mẫu: các cặp thỏa mãn là $(2, 4), (1, 3), (1, 5), (3, 5)$; có $4$ trường hợp.
- Lập tỉ lệ xác suất: $P = \frac{4}{10} = \frac{2}{5}$.

## 2. Xác suất có điều kiện thông qua thu hẹp không gian mẫu (khối 12)

**Tình huống dạy học:** Một lớp có $20$ học sinh, gồm $12$ nam và $8$ nữ. Có $7$ học sinh giỏi Toán, trong đó $5$ nam. Chọn ngẫu nhiên một học sinh từ lớp.

**Yêu cầu:** Biết học sinh được chọn là nam, hãy xác định xác suất để học sinh đó giỏi Toán.

*Hướng dẫn giải theo hướng tiếp cận bản chất:*
- Điều kiện đã cho làm *thu hẹp không gian mẫu*: chỉ xét $12$ học sinh nam.
- Lọc các trường hợp thuận lợi: trong $12$ nam có $5$ em giỏi Toán.
- Lập tỉ lệ xác suất: $P(\text{giỏi Toán} \mid \text{nam}) = \frac{5}{12}$.

## 3. Lọc ngược không gian mẫu – định hướng tư duy Bayes (khối 12)

"Lọc ngược không gian mẫu được hiểu là việc xác định lại tập kết quả ban đầu từ điều kiện đã xảy ra."

**Tình huống dạy học:** $60\%$ học sinh chọn tổ hợp A ($30\%$ đỗ ĐH), $40\%$ chọn tổ hợp B ($50\%$ đỗ ĐH). Chọn ngẫu nhiên một học sinh đã đỗ Đại học.

**Yêu cầu:** Xác định xác suất để học sinh đó thuộc nhóm chọn tổ hợp B.

Để làm rõ bản chất của bài toán và hỗ trợ học sinh hình dung mối quan hệ giữa các tỉ lệ, giáo viên hướng dẫn học sinh chuẩn hóa bài toán bằng cách xét một quần thể giả định gồm $100$ học sinh.

*Hướng dẫn giải theo hướng tiếp cận bản chất:*
- Trong $100$ học sinh có:
  - Tổ hợp A: $60$ HS $\to$ đỗ $18$ HS.
  - Tổ hợp B: $40$ HS $\to$ đỗ $20$ HS.
- Không gian mẫu mới là $38$ học sinh đã đỗ.
- Lọc trường hợp thuận lợi: $20$ học sinh thuộc tổ hợp B.
- Lập tỉ lệ xác suất: $P(B \mid \text{đỗ}) = \frac{20}{38} = \frac{10}{19}$.

Đối với các bài toán dạng Bayes, học sinh thường mắc sai lầm khi so sánh trực tiếp các tỉ lệ cục bộ (ví dụ: $20\%$ và $40\%$) mà không xét đến quy mô của từng nhóm trong toàn bộ quần thể. Việc sử dụng phương pháp giả sử số lượng cụ thể (ví dụ $100$ học sinh) giúp học sinh trực quan hóa không gian mẫu tổng thể, từ đó thực hiện thao tác "lọc ngược" một cách tự nhiên và chính xác.

## 4. Bài toán xác suất điều kiện với cấu trúc chẵn – lẻ

**Bài toán.** *Từ các số tự nhiên $1, 2, 3, \dots, 12$ chọn ngẫu nhiên $5$ số khác nhau, biết rằng trong $5$ số được chọn có ít nhất $2$ số chẵn. Tính xác suất để tổng của $5$ số được chọn là số lẻ.*

**Lời giải.**

*Bước 1. Xác định không gian mẫu ban đầu*  
Số cách chọn $5$ số từ $12$ số:

$$n(\Omega) = C_{12}^5 = 792.$$

*Bước 2. Thu hẹp không gian mẫu theo điều kiện*  
Trong các số từ $1$ đến $12$: có $6$ số chẵn và $6$ số lẻ.  
Điều kiện bài toán yêu cầu *ít nhất $2$ số chẵn*, nên ta loại các trường hợp:
- Trường hợp 1: không có số chẵn: $C_6^5 = 6$.
- Trường hợp 2: chỉ có $1$ số chẵn: $C_6^1 C_6^4 = 6 \cdot 15 = 90$.

Số phần tử của không gian mẫu sau khi lọc điều kiện:

$$n(\Omega') = 792 - (6 + 90) = 696.$$

*Bước 3. Đếm số trường hợp thỏa mãn yêu cầu*  
Tổng của $5$ số là *số lẻ* khi số lượng số lẻ được chọn là *số lẻ*. Các khả năng phù hợp với điều kiện bài toán:
- Trường hợp 1: $3$ số lẻ và $2$ số chẵn: $C_6^3 C_6^2 = 20 \cdot 15 = 300$.
- Trường hợp 2: $1$ số lẻ và $4$ số chẵn: $C_6^1 C_6^4 = 6 \cdot 15 = 90$.

Tổng số trường hợp thuận lợi: $300 + 90 = 390$.

*Bước 4. Tính xác suất*

$$P = \frac{390}{696} = \frac{65}{116}.$$

*Kết luận:* Xác suất cần tìm là $P = \frac{65}{116}$.

## 5. Bài toán xác suất với phân loại theo đồng dư

**Bài toán.** *Từ các số tự nhiên $1, 2, 3, \dots, 15$, chọn ngẫu nhiên $4$ số khác nhau, biết rằng trong $4$ số được chọn có ít nhất một số chia hết cho $3$. Tính xác suất để tổng của $4$ số được chọn chia hết cho $3$.*

**Lời giải.**

*Bước 1. Không gian mẫu ban đầu*  
Số cách chọn $4$ số từ $15$ số:

$$n(\Omega) = C_{15}^4 = 1365.$$

*Bước 2. Thu hẹp không gian mẫu theo điều kiện*  
Trong các số từ $1$ đến $15$: có $5$ số chia hết cho $3$ và $10$ số không chia hết cho $3$.  
Điều kiện bài toán yêu cầu *ít nhất một số chia hết cho $3$*. Loại trường hợp *không có số chia hết cho $3$*: $C_{10}^4 = 210$.  
Không gian mẫu sau khi lọc:

$$n(\Omega') = 1365 - 210 = 1155.$$

*Bước 3. Phân loại các số theo phần dư khi chia cho $3$*  
Các số từ $1$ đến $15$ được chia thành ba nhóm: dư $0$ ($5$ số), dư $1$ ($5$ số), dư $2$ ($5$ số).  
Tổng chia hết cho $3$ khi tổng các phần dư đồng dư $0 \pmod{3}$. Các cấu hình có thể:
- $0 + 0 + 0 + 0$: $C_5^4 = 5$.
- $1 + 1 + 1 + 0$: $C_5^3 C_5^1 = 10 \cdot 5 = 50$.
- $2 + 2 + 2 + 0$: $C_5^3 C_5^1 = 50$.
- $1 + 2 + 0 + 0$: $C_5^1 C_5^1 C_5^2 = 5 \cdot 5 \cdot 10 = 250$.

Tổng số trường hợp thuận lợi: $5 + 50 + 50 + 250 = 355$.

*Bước 4. Tính xác suất*

$$P = \frac{355}{1155} = \frac{71}{231}.$$

*Kết luận:* Xác suất cần tìm là $P = \frac{71}{231}$.

## 6. Bài toán xác suất với cấu trúc tổ hợp nhiều trường hợp

**Bài toán.** *Một hộp chứa $7$ bi đỏ và $5$ bi xanh. Lấy ngẫu nhiên $5$ bi, biết rằng trong $5$ bi được lấy có ít nhất $2$ bi đỏ. Tính xác suất để số bi đỏ nhiều hơn số bi xanh.*

**Lời giải.**

*Bước 1. Không gian mẫu ban đầu*  
Tổng số bi là $12$, số cách lấy $5$ bi: $n(\Omega) = C_{12}^5 = 792$.

*Bước 2. Thu hẹp không gian mẫu theo điều kiện*  
Điều kiện: *ít nhất $2$ bi đỏ*. Loại các trường hợp:
- $0$ bi đỏ: $C_5^5 = 1$.
- $1$ bi đỏ: $C_7^1 C_5^4 = 7 \cdot 5 = 35$.

Số phần tử của không gian mẫu sau khi lọc: $n(\Omega') = 792 - 36 = 756$.

*Bước 3. Đếm số trường hợp thỏa mãn yêu cầu*  
Yêu cầu: *số bi đỏ nhiều hơn số bi xanh*. Các khả năng:
- $3$ đỏ, $2$ xanh: $C_7^3 C_5^2 = 35 \cdot 10 = 350$.
- $4$ đỏ, $1$ xanh: $C_7^4 C_5^1 = 35 \cdot 5 = 175$.
- $5$ đỏ: $C_7^5 = 21$.

Tổng số trường hợp thuận lợi: $350 + 175 + 21 = 546$.

*Bước 4. Tính xác suất*

$$P = \frac{546}{756} = \frac{13}{18}.$$

*Kết luận:* Xác suất cần tìm là $P = \frac{13}{18}$.

## 7. Bài toán xác suất với hai lần lọc không gian mẫu

**Bài toán.** *Từ các số tự nhiên $1, 2, 3, \dots, 18$, chọn ngẫu nhiên $5$ số khác nhau, biết rằng trong $5$ số được chọn:*
- *có ít nhất một số chia hết cho $3$,*
- *có ít nhất một số chẵn.*

*Tính xác suất để tổng của $5$ số chia hết cho $3$.*

**Lời giải.**

*Bước 1. Xác định không gian mẫu ban đầu*  
Số cách chọn $5$ số từ $18$ số: $n(\Omega) = C_{18}^5 = 8568$.

*Bước 2. Lọc điều kiện thứ nhất*  
Điều kiện: *ít nhất một số chia hết cho $3$*. Trong các số từ $1$ đến $18$: có $6$ số chia hết cho $3$ và $12$ số không chia hết cho $3$.  
Loại trường hợp không có số chia hết cho $3$: $C_{12}^5 = 792$.  
Không gian mẫu sau lần lọc thứ nhất: $8568 - 792 = 7776$.

*Bước 3. Lọc điều kiện thứ hai*  
Điều kiện tiếp theo: *có ít nhất một số chẵn*. Trong các số từ $1$ đến $18$: có $9$ số chẵn và $9$ số lẻ.  
Trường hợp không có số chẵn nghĩa là toàn số lẻ. Có $9$ số lẻ nên có $C_9^5 = 126$.  
Nhưng trong $126$ trường hợp này, ta phải xét điều kiện thứ nhất. Trong các số lẻ từ $1$ đến $17$ có $3$ số chia hết cho $3$ ($3, 9, 15$) và $6$ số lẻ không chia hết cho $3$. Số cách chọn $5$ số lẻ không chia hết cho $3$ là $C_6^5 = 6$ (đã bị loại ở bước 2).  
Vậy số trường hợp cần loại thêm là: $126 - 6 = 120$.  
Không gian mẫu sau hai lần lọc: $n(\Omega') = 7776 - 120 = 7656$.

*Bước 4. Đếm biến cố cần tìm*  
Ta phân loại các số theo phần dư $\bmod 3$. Trong các số từ $1$ đến $18$: dư $0$ có $6$ số, dư $1$ có $6$ số, dư $2$ có $6$ số.  
Tổng chia hết cho $3$ khi tổng phần dư $\equiv 0 \pmod{3}$. Các cấu hình (theo lời giải bài báo; lưu ý mỗi cấu hình có chứa ít nhất một số dư $0$ hoặc cần kiểm tra đồng thời hai điều kiện lọc):
- $0 + 0 + 0 + 0 + 0$: $C_6^5 = 6$.
- $1 + 1 + 1 + 1 + 2$: $C_6^4 C_6^1 = 15 \cdot 6 = 90$.
- $2 + 2 + 2 + 2 + 1$: $C_6^4 C_6^1 = 90$.
- $0 + 1 + 1 + 2 + 2$: $C_6^1 C_6^2 C_6^2 = 6 \cdot 15 \cdot 15 = 1350$.
- $0 + 0 + 1 + 1 + 1$: $C_6^2 C_6^3 = 15 \cdot 20 = 300$.
- $0 + 0 + 2 + 2 + 2$: $C_6^2 C_6^3 = 300$.

Tổng số trường hợp thuận lợi: $6 + 90 + 90 + 1350 + 300 + 300 = 2136$.

*Bước 5. Tính xác suất*

$$P = \frac{2136}{7656} = \frac{89}{319}.$$

*Kết luận:* Xác suất cần tìm là $P = \frac{89}{319}$.

*Nhận xét sư phạm.* Bài toán này minh họa rõ *chiến lược lọc không gian mẫu nhiều bước*. Tóm lại, phương pháp đếm – lọc không gian mẫu giúp làm rõ bản chất của xác suất và hạn chế sai sót khi giải toán. Cách tiếp cận này vừa đơn giản, trực quan, vừa phù hợp với học sinh phổ thông. Hy vọng phương pháp sẽ góp phần nâng cao hiệu quả dạy và học xác suất.
