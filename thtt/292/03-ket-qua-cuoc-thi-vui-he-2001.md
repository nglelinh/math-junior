---
layout: thtt_article
title: "Kết quả Cuộc thi Vui hè 2001"
slug: "03-ket-qua-cuoc-thi-vui-he-2001"
section: "Cuộc thi Vui hè 2001"
author: "Tòa soạn THTT"
issue: 292
month: "10"
year: 2001
magazine_pages: "4–5, 11"
pages: "4–5, 11"
lang: vi
permalink: /thtt/292/03-ket-qua-cuoc-thi-vui-he-2001/
---

Cuộc thi mini *Vui hè 2001* được rất đông bạn đọc từ mọi miền đất nước tham gia. Số bạn giải đúng từ $3$ bài trở lên khá nhiều, có $22$ bạn đoạt giải (trong đó hai bạn đoạt giải Nhất đã giải hoàn chỉnh tất cả các câu). Dưới đây là lời giải vắn tắt và danh sách đoạt giải.

## Lời giải

### Bài 1. Tìm ong

Ghi vị trí các ô ở tổ ong theo các cột $A, B, C, D, E, F, G, H, K$ từ trái sang phải, theo các số tự nhiên $1, 2, 3, 4, \dots$ từ dưới lên trên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/292/figures/fig-292-01-vui-he-bai1-to-ong.svg' | relative_url }}" alt="Sơ đồ tổ ong các cột A đến K của Bài 1 Tìm ong">
  <figcaption>Sơ đồ tổ ong Bài 1</figcaption>
</figure>

Nếu mỗi ô trống chỉ chứa $1$ con ong thì không thỏa mãn đề bài vì hai viên phấn ở ô $A1$ phải có ong ở ô $A2$ và $B1$, lúc đó $3$ con ong đặt $3$ viên phấn vào ô $C1$ không thể chui vào $3$ ô trống không kề nhau, kể cả $A2$ và $B1$ (Cách khác: xét tổng số các ô trống và các viên phấn hoa).

Trong thực tế $3$ con ong không thể chui vào cùng $1$ ô. Vậy chỉ xảy ra: mỗi ô trống chứa không quá $2$ con ong. Từ đó có nhiều đáp án nhưng đều xuất phát từ chỗ ong ở $A2$ và $B1$.

Bạn Nguyễn Thị Kim Huế (8C, THCS Phạm Huy Thông, Hưng Yên) đề nghị thêm điều kiện: nếu các con ong đặt các viên phấn hoa vào cùng một ô thì phải chui vào các ô khác nhau. Với điều kiện này, từ lời giải LG(1) có ong ở $(E1, F3, F3, G1, K1)$ chỉ có thể chuyển thành LG(2) $(E1, F3, F3, G1, H2)$, LG(3) $(E1, F3, F3, H2, H2)$, LG(4) $(F1, F3, F3, H2, H2)$.

### Bài 2. Gỡ rối

Bài toán trở nên dễ giải hơn nếu ta chuyển về xét cách gỡ rối như hình bên. Muốn gỡ nút của sợi dây ra khỏi một thanh (mà không thể đưa nút qua hai đầu thanh) ta nới rộng đoạn dây $A$ rồi di chuyển về phía cuộn len $B$ theo chiều mũi tên đến lúc có thể vòng đoạn dây $A$ ra phía ngoài cuộn len sao cho đoạn dây $A$ không lập thành nút với các sợi dây $A_1$ và $A_2$ nữa, sau đó kéo dây về phía cuộn len.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/292/figures/fig-292-02-vui-he-bai2-go-roi.svg' | relative_url }}" alt="Hình vẽ cách gỡ rối sợi dây khỏi thanh cố định ở Bài 2">
  <figcaption>Cách gỡ rối sợi dây Bài 2</figcaption>
</figure>

Để gỡ sợi dây ra khỏi kéo ta làm theo cách như trên với chú ý: suốt trong lúc di chuyển về phía cuộn len hai đoạn dây nối $A$ với $A_1$ và $A$ với $A_2$ phải luôn giữ tách rời nhau, không được xoắn vào nhau.

### Bài 3. Xếp số

Xét phép cộng hai số có $3$ chữ số cho kết quả có $4$ chữ số: $\overline{abc} + \overline{def} = \overline{1ghk}$.

Dễ thấy chữ số hàng nghìn là $1$. Giả sử $1 < c < f$ cùng với $k \ne 1$ ta thấy $c + f$ có $24$ trường hợp, nhưng bằng cách thử trực tiếp chỉ có các trường hợp $c + f$ bằng $2 + 6$, $2 + 7$, $3 + 5$, $3 + 9$, $4 + 5$, $4 + 9$, $6 + 9$, $7 + 9$ là thỏa mãn. Ứng với nó là $48$ cách xếp (tức là $1$ cách của đầu bài và $47$ cách đổi chỗ). Đổi chỗ $2$ số hạng trên dưới lại được $48$ cách nữa. Vậy có **$96$ cách** sắp xếp được phép cộng đúng.

*Ví dụ:*
- $342 + 756 = 1098$
- $432 + 657 = 1089$
- $743 + 859 = 1602$
- $624 + 879 = 1503$
- $826 + 479 = 1305$
- $437 + 589 = 1026$
- $847 + 359 = 1206$.

### Bài 4. Chuyển quân

Đánh số mọi ô mà các quân cờ có thể chuyển đến như hình bên. Các bước chuyển lập thành đường gấp khúc khép kín, trong đó mỗi bước chuyển biểu thị bởi $1$ đoạn thẳng. Vẽ lại đường gấp khúc khép kín này thành vòng tròn $16$ đỉnh, ta thấy mỗi quân ở một ô nào đó có thể chuyển (không lặp lại) đến một ô bất kì khác trong $16$ ô theo $2$ cách: cùng chiều kim đồng hồ hoặc ngược chiều kim đồng hồ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/292/figures/fig-292-03-vui-he-bai4-chuyen-quan.svg' | relative_url }}" alt="Sơ đồ 16 ô và vòng tròn chuyển quân của Bài 4">
  <figcaption>Sơ đồ chuyển quân Bài 4</figcaption>
</figure>

Để đặt quân vào được ô trống cần chú ý $2$ điều: chuyển các quân chỉ theo một chiều và nếu quân nào chuyển đến gặp quân đứng trước nó thì phải chuyển quân đứng trước đi để có ô trống cho quân sau.

Mỗi quân cần ít nhất $8$ bước chuyển và $4$ quân cần ít nhất $4 \times 8 = 32$ bước chuyển. Cách dễ thấy nhất là cả $4$ quân đều chuyển từng bước một theo cùng một chiều.

### Bài 5. Vườn hoa

Do hai đường tròn bằng nhau nên độ dài cung $\widehat{CpD}$ bằng cung $\widehat{CnD}$, tức độ dài đường dạo quanh vườn bằng chu vi đường tròn bán kính $R = \dfrac{AB}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/292/figures/fig-292-04-vui-he-bai5-vuon-hoa.svg' | relative_url }}" alt="Hình vẽ đường tròn vườn hoa Bài 5">
  <figcaption>Sơ đồ vườn hoa Bài 5</figcaption>
</figure>

Theo giả thiết ta có $2\pi R + 2R = 348\,(\text{m})$. Lấy $\pi \approx \dfrac{22}{7}$ suy ra:
$$R \approx \frac{348}{2\left(\dfrac{22}{7} + 1\right)} = \frac{348}{2 \times \dfrac{29}{7}} = 42\,(\text{m}).$$
Vậy diện tích phần trồng hoa là:
$$\frac{\pi R^2}{2} \approx \frac{22 \times 42 \times 42}{7 \times 2} = 11 \times 6 \times 42 = 2772\,(\text{m}^2).$$
(Tùy theo cách lấy độ chính xác của $\pi$, đáp số chấp nhận được từ $2772\,\text{m}^2$ đến $2773\,\text{m}^2$).

### Bài 6. Điền số

Do $1 = 2^0, 2 = 2^1, \dots, 256 = 2^8$ nên bài toán thật ra chỉ là xếp một ma phương bậc $3$ đơn giản từ các số $0, 1, 2, 3, 4, 5, 6, 7, 8$. Nếu chú ý đến vị trí thì có $8$ cách xếp.

Điểm mấu chốt trong lập luận là từ giả thiết ta có:
$$a_1 a_2 a_3 = a_4 a_5 a_6 = a_7 a_8 a_9 = a_1 a_4 a_7 = a_2 a_5 a_8 = a_3 a_6 a_9 = a_1 a_5 a_9 = a_3 a_5 a_7 = A.$$
Ta có $A^3 = 2^{36}$. Mặt khác:
$$B = (a_1 a_5 a_9)(a_2 a_5 a_8)(a_3 a_5 a_7)(a_4 a_5 a_6) = A^4 = 2^{48}.$$
Đặt $C = a_1 a_2 a_3 a_4 a_5 a_6 a_7 a_8 a_9 = A^3$. Từ $B = C \cdot a_5^3$ hay $2^{48} = 2^{36} \cdot a_5^3$ suy ra $a_5 = 2^4 = 16$.

Sau đây là một cách điền:

| 32 | 1 | 128 |
| :---: | :---: | :---: |
| **64** | **16** | **4** |
| **2** | **256** | **8** |

## Danh sách các bạn đoạt giải Cuộc thi Vui hè 2001

- **Giải nhất (2 giải):**
  1. Trần Mạnh Cường, lớp 8B, THCS Lê Hồng Phong, Tx. Yên Bái, Yên Bái.
  2. Hàn Ngọc Đức, 12C, THPT Mỹ Hào, Hưng Yên.
- **Giải nhì (6 giải):** Lê Thị Thu Trang (Hải Dương), Hoàng Kiên Trung (Thanh Hóa), Bùi Văn Trường (Nam Định), Phan Đức Thiện (Hà Tĩnh), Võ Thông Thái (Khánh Hòa), Trần Vũ Diệu (Nam Định).
- **Giải ba (14 giải):** Trần Văn Hinh (Nam Định), Nguyễn Quốc Hùng (Nghệ An), Trương Xuân Chiến (Hà Tĩnh), Đinh Văn Năm (Nam Định), Nguyễn Văn Vững (Hải Dương), Vũ Trung Dũng (Phú Thọ), Bạch Văn Huấn (Lâm Đồng), Trần Thị Chiến (Bắc Ninh), Đặng Lam Sơn (Thái Bình), Nguyễn Quang Đạt (Yên Bái), Phạm Trung Hiếu (Nghệ An), Cao Ngọc Cường (Nghệ An), Nguyễn Vũ Quang Triết (An Giang), Phan Trung Kiên (Nghệ An).
