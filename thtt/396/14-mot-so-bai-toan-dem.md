---
layout: thtt_article
title: "Một số bài toán đếm"
slug: "14-mot-so-bai-toan-dem"
section: "Diễn đàn dạy học toán"
author: "Hà Văn Thắng (Giáo viên THPT Yên Dũng số 1, Bắc Giang)"
issue: 396
month: "06"
year: 2010
magazine_pages: "29–31"
pages: "29–31"
lang: vi
permalink: /thtt/396/14-mot-so-bai-toan-dem/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/396/photos/header-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Các bài toán về phép đếm trong phần Tổ hợp thường làm học sinh bối rối khi tìm lời giải. Từ đó dẫn đến tâm lí sợ các bài tập dạng này. Trong bài viết này tác giả sẽ trình bày một số dạng toán và cách giải chúng nhằm giúp các bạn học sinh tự tin hơn khi gặp các bài toán đếm.

### DẠNG 1. Sắp xếp các đối tượng vào các vị trí

Cho $A$ là tập gồm $m$ phần tử và $B$ là tập gồm $n$ vị trí khác nhau. Yêu cầu bài toán là sắp xếp các phần tử của tập hợp $A$ vào các vị trí trong tập hợp $B$ theo một điều kiện nào đó.

**Cách giải.** Ta xem trong hai tập $A$ và $B$ tập nào ít phần tử hơn thì phần tử của tập đó được chọn phần tử của tập còn lại.

**Thí dụ 1.** *Cho tập hợp $A = \{1; 2; 3; 4; 5\}$. Từ tập $A$ lập được bao nhiêu số:*
- a) *Có 6 chữ số sao cho trong mỗi số đó số 1 xuất hiện hai lần, còn các số khác xuất hiện đúng một lần?*
- b) *Có 7 chữ số sao cho trong mỗi số đó số 1 xuất hiện hai lần, số 2 xuất hiện ba lần còn các số khác xuất hiện không quá một lần?*

**Lời giải.**

a) Tập $B$ gồm 6 vị trí (ô). Ta thấy tập $A$ có 5 phần tử, còn số cần lập có 6 chữ số (6 vị trí). Như vậy các phần tử của $A$ sẽ chọn các vị trí. Thực hiện các bước liên tiếp:
- Đặt số 5 vào 1 trong 6 ô trên: Có 6 cách.
- Đặt số 4 vào 1 trong 5 ô còn lại: Có 5 cách.
- Đặt số 3 vào 1 trong 4 ô còn lại: Có 4 cách.
- Đặt số 2 vào 1 trong 3 ô còn lại: Có 3 cách.
- Cuối cùng số 1 phải đặt vào 2 ô cuối cùng, tức là có 1 cách đặt.

Theo quy tắc nhân có $6 \cdot 5 \cdot 4 \cdot 3 = 360$ (số).

b) Tập $B$ gồm 7 vị trí (ô). Ta thực hiện các bước liên tiếp:
- Đặt số 1: Chọn 2 ô trong 7 ô có $C_7^2$ cách.
- Đặt số 2: Chọn 3 ô trong 5 ô còn lại có $C_5^3$ cách. Khi đó còn lại 2 ô và 3 số $3, 4, 5$.
- Ô còn lại thứ nhất có 3 cách chọn số.
- Ô còn lại thứ 2 có 2 cách chọn số.

Theo quy tắc nhân có $C_7^2 \cdot C_5^3 \cdot 3 \cdot 2 = 1260$ (số). $\blacksquare$

### DẠNG 2. Phương pháp lập bảng

**Thí dụ 2.** *Đội thanh niên xung kích của một trường phổ thông có 12 học sinh, gồm 5 học sinh lớp A, 4 học sinh lớp B, 3 học sinh lớp C. Cần chọn 4 học sinh đi làm nhiệm vụ, sao cho mỗi lớp có ít nhất 1 học sinh. Hỏi có bao nhiêu cách chọn như vậy?*

**Hướng dẫn giải.** Ta lập bảng sau để phân chia các trường hợp có thể xảy ra:

| Trường hợp | Lớp A (5 hs) | Lớp B (4 hs) | Lớp C (3 hs) | Số cách chọn |
|---|---|---|---|---|
| 1 | 1 | 1 | 2 | $C_5^1 \cdot C_4^1 \cdot C_3^2 = 60$ |
| 2 | 1 | 2 | 1 | $C_5^1 \cdot C_4^2 \cdot C_3^1 = 90$ |
| 3 | 2 | 1 | 1 | $C_5^2 \cdot C_4^1 \cdot C_3^1 = 120$ |
| **Kết quả** | | | | **270** |

**Thí dụ 3.** *Trong một môn học, thầy giáo có 30 câu hỏi khác nhau gồm 5 câu hỏi khó, 10 câu hỏi trung bình, 15 câu hỏi dễ. Từ 30 câu hỏi đó có thể lập được bao nhiêu đề kiểm tra, mỗi đề gồm 5 câu hỏi khác nhau, sao cho trong mỗi đề nhất thiết phải đủ ba loại câu hỏi (khó, trung bình, dễ) và số câu hỏi dễ không ít hơn 2?*

**Hướng dẫn giải.** Ta cũng lập bảng sau để phân chia các trường hợp:

| Trường hợp | Khó (5) | TB (10) | Dễ (15) | Số cách chọn |
|---|---|---|---|---|
| 1 | 1 | 2 | 2 | $C_5^1 \cdot C_{10}^2 \cdot C_{15}^2 = 23625$ |
| 2 | 2 | 1 | 2 | $C_5^2 \cdot C_{10}^1 \cdot C_{15}^2 = 10500$ |
| 3 | 1 | 1 | 3 | $C_5^1 \cdot C_{10}^1 \cdot C_{15}^3 = 22750$ |
| **Kết quả** | | | | **56875** |

**Thí dụ 4.** *Một hộp đựng 11 tấm thẻ được đánh số từ 1 đến 11. Hỏi có bao nhiêu cách lấy ra 6 thẻ để tổng số ghi trên 6 thẻ đó là một số lẻ?*

**Hướng dẫn giải.** Để cho tiện ta gọi thẻ ghi số lẻ là thẻ lẻ, thẻ ghi số chẵn là thẻ chẵn. Muốn tổng số ghi trên 6 thẻ lấy ra là số lẻ thì số thẻ lẻ phải là lẻ. Vì vậy ta có bảng phân chia các trường hợp như sau:

| Trường hợp | Số thẻ lẻ được lấy ra (6) | Số thẻ chẵn được lấy ra (5) | Số cách lấy |
|---|---|---|---|
| 1 | 1 | 5 | $C_6^1 \cdot C_5^5 = 6$ |
| 2 | 3 | 3 | $C_6^3 \cdot C_5^3 = 200$ |
| 3 | 5 | 1 | $C_6^5 \cdot C_5^1 = 30$ |
| **Kết quả** | | | **236** |

### DẠNG 3. Phương pháp tạo "vách ngăn"

Khi bài toán yêu cầu xếp hai hoặc nhiều các phần tử không đứng cạnh nhau. Chúng ta có thể tạo ra các "vách ngăn" các phần tử này trước khi xếp chúng.

**Thí dụ 5.** *Có 6 học sinh và 2 thầy giáo được xếp thành hàng ngang. Hỏi có bao nhiêu cách sắp xếp sao cho 2 thầy giáo không đứng cạnh nhau?*

**Lời giải.** Trước hết, xếp 6 học sinh thành một hàng: Có $6!$ cách. Khi đó mỗi học sinh đóng vai trò là một vách ngăn và tạo nên 7 vị trí có thể xếp 2 thầy giáo vào đó. Xếp 2 thầy giáo vào 2 trong 7 vị trí: Có $A_7^2$ cách. Theo quy tắc nhân có tất cả $6! \cdot A_7^2 = 30240$ cách sắp xếp. $\blacksquare$

**Thí dụ 6.** *Cho tập $A = \{2; 5\}$. Hỏi có thể lập được bao nhiêu số có 10 chữ số sao cho không có hai chữ số 2 nào đứng cạnh nhau?*

**Lời giải.**
- *Trường hợp 1.* Số có 10 chữ số 5: Chỉ có 1 số duy nhất.
- *Trường hợp 2.* Số có 9 chữ số 5 và 1 chữ số 2. Xếp 9 số 5 thành hàng: Có 1 cách. Tạo nên 10 vị trí để xếp số 2: Có $C_{10}^1$ cách.
- *Trường hợp 3.* Số có 8 chữ số 5 và 2 chữ số 2: Có $C_9^2$ số.
- *Trường hợp 4.* Số có 7 chữ số 5 và 3 chữ số 2: Có $C_8^3$ số.
- *Trường hợp 5.* Số có 6 chữ số 5 và 4 chữ số 2: Có $C_7^4$ số.
- *Trường hợp 6.* Số có 5 chữ số 5 và 5 chữ số 2: Có $C_6^5$ số.

Kết quả có $1 + C_{10}^1 + C_9^2 + C_8^3 + C_7^4 + C_6^5 = 144$ (số). $\blacksquare$

### DẠNG 4. Phương pháp "buộc" các phần tử

Đối ngẫu với phương pháp tạo "vách ngăn" là phương pháp "buộc" các phần tử. Các bài tập dạng này yêu cầu xếp hai hoặc nhiều phần tử đứng cạnh nhau. Vì vậy ta "buộc" các phần tử này thành một nhóm và coi như một phần tử.

**Thí dụ 7.** *Một nhóm học sinh gồm 4 học sinh lớp A, 3 học sinh lớp B, 5 học sinh lớp C. Hỏi có bao nhiêu cách sắp xếp các học sinh trên thành một hàng ngang sao cho 4 học sinh lớp A đứng cạnh nhau, 3 học sinh lớp B đứng cạnh nhau?*

**Hướng dẫn giải.** Ta "buộc" 4 học sinh lớp A lại và coi như một phần tử $A$, "buộc" 3 học sinh lớp B lại coi như phần tử $B$. Khi đó xếp 7 học sinh (gồm 5 học sinh lớp C và 2 phần tử $A, B$) thành một hàng có $7!$ cách. Sau đó xếp thứ tự trong nhóm $A$ có $4!$ cách; xếp thứ tự nhóm $B$ có $3!$ cách. Tóm lại, có cả thảy là $7! \cdot 4! \cdot 3! = 725760$ cách sắp xếp. $\blacksquare$

### DẠNG 5. Phương pháp tìm gián tiếp: Xét bài toán đối

Khi giải bài toán bằng cách giải trực tiếp gặp khó khăn do xảy ra quá nhiều trường hợp, chúng ta tìm gián tiếp bằng cách xét bài toán đối.

**Thí dụ 8.** *Trong hộp có 20 quả cầu kích thước giống nhau gồm 10 quả cầu xanh, 10 quả cầu vàng. Hỏi có bao nhiêu cách lấy ra 9 quả cầu sao cho 9 quả lấy ra đó có đủ cả hai màu?*

**Lời giải.** Lấy ra 9 quả cầu trong 20 quả cầu: Có $C_{20}^9$ cách. Xét bài toán đối: Lấy ra 9 quả cầu không đủ cả 2 loại xanh, vàng, tức là 9 quả lấy ra hoàn toàn là màu xanh hoặc hoàn toàn là màu vàng: Có $C_{10}^9 + C_{10}^9$ cách.

Như vậy có $C_{20}^9 - 2\cdot C_{10}^9 = 167940$ cách lấy ra 9 quả cầu thỏa mãn yêu cầu bài toán. $\blacksquare$

### Bài tập tự giải

1. Cho $A = \{1; 2; 3; 4\}$. Từ tập $A$ lập được bao nhiêu số có 7 chữ số sao cho trong mỗi số đó chữ số 4 xuất hiện 3 lần, còn các số khác xuất hiện đúng 1 lần? *(Lưu ý: tổng số chữ số với 4 xuất hiện 3 lần và 3 số kia mỗi số 1 lần là 6 chữ số; giữ nguyên theo bản in gốc).*
2. Có bao nhiêu số tự nhiên có 7 chữ số, biết rằng chữ số 2 có mặt đúng một lần, chữ số 3 có mặt đúng 3 lần còn các chữ số còn lại có mặt không quá một lần?
3. Cho $A = \{1; 2; 3; 4; 5\}$. Từ tập $A$ lập được bao nhiêu số có 6 chữ số sao cho trong mỗi số đó chữ số đứng sau nhỏ hơn số đứng ngay trước nó?
4. Trên sân ga có đoàn tàu gồm 5 toa tàu và có 15 vị khách.
   - a) Có bao nhiêu cách xếp các vị khách lên tàu sao cho mỗi toa có đúng 1 vị khách?
   - b) Có bao nhiêu cách xếp 15 vị khách lên tàu sao cho mỗi toa có đúng 3 người?
   - c) Có bao nhiêu cách xếp 15 vị khách lên tàu sao cho toa 1 và toa 2 có 4 vị khách; toa 2 và toa 3 mỗi toa có 1 vị khách, toa 4 có 5 vị khách và toa 5 không có vị khách nào? *(Giữ nguyên bản in gốc).*
   - d) Có bao nhiêu cách xếp 15 vị khách lên tàu sao cho: một toa có 5 vị khách, một toa có 4 vị khách, một toa có 3 vị khách, một toa có 2 vị khách, một toa có 1 vị khách?
5. Một đội thanh niên tình nguyện gồm 15 người với 12 nam và 3 nữ. Hỏi có bao nhiêu cách phân công về giúp đỡ 3 tỉnh miền núi, sao cho mỗi tỉnh có 4 nam và 1 nữ?
6. Cho các số $1, 2, 5, 7, 8$. Có bao nhiêu cách lập ra một số gồm ba chữ số khác nhau từ 5 số trên sao cho số đó nhỏ hơn $278$?
7. Cho bao nhiêu số có 7 chữ số sao cho tổng các chữ số của mỗi số là một số chẵn?
8. Có 5 nhà toán học nam, 3 nhà toán học nữ và 4 nhà vật lí nam. Lập một đoàn công tác 3 người cần có cả nam và nữ, cần có cả nhà toán học và nhà vật lí. Hỏi có bao nhiêu cách?
9. Một nhóm học sinh gồm 7 nam và 6 nữ. Thầy giáo cần chọn ra 5 em tham dự lễ mít tinh tại trường với yêu cầu có cả nam và nữ. Hỏi có bao nhiêu cách chọn?
