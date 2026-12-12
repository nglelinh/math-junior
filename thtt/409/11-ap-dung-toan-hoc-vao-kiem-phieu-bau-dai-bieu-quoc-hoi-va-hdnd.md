---
layout: thtt_article
title: "Áp dụng toán học vào kiểm phiếu bầu Đại biểu Quốc hội và Hội đồng nhân dân các cấp"
slug: "11-ap-dung-toan-hoc-vao-kiem-phieu-bau-dai-bieu-quoc-hoi-va-hdnd"
section: "Toán học và đời sống"
author: "Vũ Hữu Bình (Hà Nội)"
issue: 409
month: "07"
year: 2011
magazine_pages: "28–30"
pages: "28–30"
lang: vi
permalink: /thtt/409/11-ap-dung-toan-hoc-vao-kiem-phieu-bau-dai-bieu-quoc-hoi-va-hdnd/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/409/photos/header-toan-hoc-doi-song.webp' | relative_url }}" alt="Toán học và Đời sống">
</figure>

Cuộc bầu cử Đại biểu Quốc hội và Đại biểu Hội đồng nhân dân các cấp vừa diễn ra trên cả nước vào ngày 22/5/2011. Nhiều bạn đọc đặt câu hỏi *"Kiểm phiếu như thế nào cho chính xác, nhanh và dễ làm?"* Bài viết này xin đề cập đến vấn đề đó.

Ở mỗi đơn vị bầu cử trong cuộc bầu cử vừa qua, hoặc bầu $3$ trong $5$ ứng viên, hoặc bầu $4$ trong $6$ ứng viên, hoặc bầu $5$ trong $7$ ứng viên, như vậy:
- Số người bị loại là $2$;
- Số người được bầu là $3$, hoặc $4$, hoặc $5$ (số người được bầu nhiều hơn số người bị loại).

### A. Cách thứ nhất (Kiểm phiếu xuôi bằng cách ghi số phiếu bầu)

Ghi số phiếu bầu cho mỗi ứng viên theo từng nhóm $5$ phiếu (dạng ô vuông gạch chéo). Ta không dùng cách này vì nó không thích hợp khi số người được bầu nhiều hơn số người bị loại.

### B. Cách thứ hai (Kiểm phiếu ngược bằng cách ghi số phiếu không bầu)

Ghi số phiếu không bầu cho mỗi ứng viên theo từng nhóm $5$ phiếu rồi dùng phép trừ để tính số phiếu bầu cho mỗi ứng viên. Cách này nhanh hơn cách thứ nhất, nhưng ta cũng không dùng vì việc ghi như vậy mất nhiều thời gian hơn việc xếp phiếu theo từng dạng rồi đếm.

### C. Cách thứ ba (Kiểm phiếu ngược bằng cách xếp phiếu theo từng dạng rồi đếm)

Cách này được nhiều nơi sử dụng trong cuộc bầu cử vừa qua.

**Công việc 1. Xếp phiếu theo từng loại và từng dạng.**
- Mở phiếu ra và xếp theo ba loại:
  - Phiếu hợp lệ bầu đủ (gạch tên đúng $2$ người);
  - Phiếu hợp lệ bầu thiếu (gạch tên nhiều hơn $2$ người, nhưng không gạch tên tất cả);
  - Phiếu không hợp lệ.
- Trong ba loại phiếu trên, các phiếu hợp lệ bầu đủ chiếm hầu hết (thông thường là trên $90\%$ số phiếu). Do đó, ta xếp các phiếu loại này theo từng dạng phiếu gạch tên các ứng viên 1-2, 1-3, ... Bài viết này lấy thí dụ minh họa trong trường hợp bầu $3$ trong $5$ ứng viên. Khi đó có $10$ dạng phiếu gạch tên các ứng viên 1-2, 1-3, 1-4, 1-5, 2-3, 2-4, 2-5, 3-4, 3-5, 4-5. (Các trường hợp bầu $4$ trong $6$ ứng viên, bầu $5$ trong $7$ ứng viên được làm hoàn toàn tương tự).

**Công việc 2. Kiểm phiếu hợp lệ bầu đủ.** Ghi số phiếu của mỗi dạng vào bảng sau (các số liệu trong bảng là một thí dụ minh họa):

| Cặp bị gạch | 1-2 | 1-3 | 1-4 | 1-5 | Tổng không bầu |
|---|---|---|---|---|---|
| **Ứng viên 1** | 10 | 13 | 20 | 8 | **51** |
| **Ứng viên 2** *(1-2, 2-3, 2-4, 2-5)* | 10 | 14 | 21 | 7 | **52** |
| **Ứng viên 3** *(1-3, 2-3, 3-4, 3-5)* | 13 | 14 | 16 | 5 | **48** |
| **Ứng viên 4** *(1-4, 2-4, 3-4, 4-5)* | 20 | 21 | 16 | 11 | **68** |
| **Ứng viên 5** *(1-5, 2-5, 3-5, 4-5)* | 8 | 7 | 5 | 11 | **31** |

Cộng các số ở từng hàng ngang rồi ghi kết quả vào ô cuối cùng, đó chính là số phiếu không bầu cho các ứng viên $1, 2, 3, 4, 5$. Ở thí dụ minh họa trên, số phiếu không bầu cho các ứng viên $1, 2, 3, 4, 5$ thứ tự là $51, 52, 48, 68, 31$.

**Công việc 3. Kiểm các phiếu hợp lệ bầu thiếu.** Số phiếu loại này rất ít, ta ghi số phiếu không bầu cho mỗi ứng viên (tương tự như cách thứ hai). Chẳng hạn có $11$ phiếu loại này, trong đó số phiếu không bầu cho các ứng viên $1, 2, 3, 4, 5$ theo thứ tự là $7, 8, 11, 8, 2$.

**Công việc 4. Tổng hợp kết quả.** Có ba bước:
- *Bước 1. Tính số phiếu không bầu cho mỗi ứng viên:*
  - Ứng viên 1: $51 + 7 = 58$ (phiếu).
  - Ứng viên 2: $52 + 8 = 60$ (phiếu).
  - Ứng viên 3: $48 + 11 = 59$ (phiếu).
  - Ứng viên 4: $68 + 8 = 76$ (phiếu).
  - Ứng viên 5: $31 + 2 = 33$ (phiếu).
- *Bước 2. Tính số phiếu hợp lệ:* Lấy số phiếu hợp lệ bầu đủ (tổng số các phiếu của $10$ dạng) cộng với số phiếu hợp lệ bầu thiếu: $125 + 11 = 136$.
- *Bước 3. Tính số phiếu bầu cho mỗi ứng viên:*
  - Ứng viên 1 được: $136 - 58 = 78$ (phiếu).
  - Ứng viên 2 được: $136 - 60 = 76$ (phiếu).
  - Ứng viên 3 được: $136 - 59 = 77$ (phiếu).
  - Ứng viên 4 được: $136 - 76 = 60$ (phiếu).
  - Ứng viên 5 được: $136 - 33 = 103$ (phiếu).

### D. Cách thứ tư (Cách cải tiến)

**Công việc 1. Xếp phiếu theo từng loại và từng dạng.** Như công việc 1 của cách thứ ba.

**Công việc 2. Kiểm các phiếu hợp lệ bầu đủ theo hai bước.**

*Bước 1.* Ghi số phiếu của mỗi dạng vào bảng tam giác sau:

| | Cột 2' | Cột 3' | Cột 4' | Cột 5' | Tổng hàng |
|---|---|---|---|---|---|
| **Hàng $\overline{1}$** | 1-2: **10** | 1-3: **13** | 1-4: **20** | 1-5: **8** | $\overline{1} = 51$ |
| **Hàng $\overline{2}$** | | 2-3: **14** | 2-4: **21** | 2-5: **7** | $\overline{2} = 42$ |
| **Hàng $\overline{3}$** | | | 3-4: **16** | 3-5: **5** | $\overline{3} = 21$ |
| **Hàng $\overline{4}$** | | | | 4-5: **11** | $\overline{4} = 11$ |
| **Tổng cột** | $2' = 10$ | $3' = 27$ | $4' = 57$ | $5' = 31$ | $n = \mathbf{125}$ |

Cộng các số ở từng hàng ngang rồi ghi kết quả vào cột cuối (kí hiệu là $\overline{1}, \overline{2}, \overline{3}, \overline{4}$). Cộng các số ở từng cột dọc rồi ghi kết quả vào dòng cuối (kí hiệu là $2', 3', 4', 5'$). Tiếp tục cộng các số ở hàng ngang cuối cùng rồi ghi kết quả vào cột cuối (kí hiệu là $n$). Chú ý rằng

$$\overline{1} + \overline{2} + \overline{3} + \overline{4} = 2' + 3' + 4' + 5' = n.$$

*Bước 2.* Tính số phiếu bầu cho mỗi ứng viên (trong các phiếu hợp lệ bầu đủ):
- Ứng viên 1 được: $n - \overline{1} = 125 - 51 = 74$ (phiếu).
- Ứng viên 2 được: $n - \overline{2} - 2' = 125 - 42 - 10 = 73$ (phiếu).
- Ứng viên 3 được: $n - \overline{3} - 3' = 125 - 21 - 27 = 77$ (phiếu).
- Ứng viên 4 được: $n - \overline{4} - 4' = 125 - 11 - 57 = 57$ (phiếu).
- Ứng viên 5 được: $n - 5' = 125 - 31 = 94$ (phiếu).

**Công việc 3. Kiểm các phiếu hợp lệ bầu thiếu** bằng cách ghi số phiếu bầu cho mỗi ứng viên (tương tự như cách thứ nhất). Với số liệu minh họa trên, có $11$ phiếu loại này, trong đó số phiếu bầu cho các ứng viên $1, 2, 3, 4, 5$ theo thứ tự là $4, 3, 0, 3, 9$.

**Công việc 4. Tổng hợp kết quả.** Cộng số phiếu bầu cho mỗi ứng viên ở hai loại phiếu hợp lệ bầu đủ và bầu thiếu:
- Ứng viên 1 được: $74 + 4 = 78$ (phiếu).
- Ứng viên 2 được: $73 + 3 = 76$ (phiếu).
- Ứng viên 3 được: $77 + 0 = 77$ (phiếu).
- Ứng viên 4 được: $57 + 3 = 60$ (phiếu).
- Ứng viên 5 được: $94 + 9 = 103$ (phiếu).

### E. So sánh cách thứ ba và cách thứ tư

Cách thứ ba có nhiều ưu điểm hơn cách thứ nhất và cách thứ hai nhờ việc xếp theo từng dạng rồi đếm phiếu. Tuy nhiên, cách thứ tư còn có nhiều ưu điểm hơn cách thứ ba:

- **Ở công việc 2 (Kiểm các phiếu hợp lệ bầu đủ):** Cách thứ ba đòi hỏi ghi kết quả vào $20$ ô và mỗi kết quả phải viết hai lần nên rất dễ nhầm. Trong khi đó cách thứ tư chỉ đòi hỏi ghi kết quả vào $10$ ô. Trong cách thứ tư còn có phép thử $\overline{1} + \overline{2} + \overline{3} + \overline{4} = 2' + 3' + 4' + 5'$ cho phép phát hiện ngay ra lỗi cộng sai (nếu có).
- **Ở công việc 3 (Kiểm các phiếu hợp lệ bầu thiếu):** Cách thứ tư thực hiện kiểm phiếu xuôi, nhanh hơn cách thứ ba thực hiện kiểm phiếu ngược vì ở các phiếu hợp lệ bầu thiếu thì số người được bầu thường ít hơn nhiều so với số người bị gạch tên.
- **Ở công việc 4 (Tổng hợp kết quả):** Với cách thứ tư, không phải tìm số phiếu hợp lệ bầu đủ, vì nó đã được thể hiện là số $n$ trong bảng. Cách thứ tư còn cho ta công thức tính số phiếu bầu cho mỗi ứng viên trong các phiếu hợp lệ bầu đủ:

$$P_a = n - \overline{a} - a',$$

trong đó $n$ là số phiếu hợp lệ bầu đủ (gạch tên đúng $2$ người); $\overline{a}$ là số phiếu mà ứng viên thứ $a$ là người đầu tiên kể từ trên xuống dưới trong số hai người bị gạch tên; $a'$ là số phiếu mà ứng viên thứ $a$ là người thứ hai kể từ trên xuống dưới trong số hai người bị gạch tên; $P_a$ là số phiếu bầu cho ứng viên thứ $a$.

Công việc 2 và công việc 3 được giao cho hai nhóm tiến hành đồng thời. Sau đó chỉ với vài phép cộng hai số là đã hoàn tất kết quả kiểm phiếu. Các bạn hãy tự tìm cách kiểm phiếu trong trường hợp số người bị loại khác $2$.
