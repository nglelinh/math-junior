---
layout: thtt_article
title: "Nghịch đảo hình học với Descartes và Công chúa Elisabeth"
slug: "11-nghich-dao-hinh-hoc-voi-descartes-va-cong-chua-elisabeth"
section: "Lịch sử toán học"
author: "Phan Thanh Quang (Theo Elisabeth Busser trong Recherche số tháng 7–8 năm 2004)"
issue: 332
month: "02"
year: 2005
magazine_pages: "24–25"
pages: "24–25"
lang: vi
permalink: /thtt/332/11-nghich-dao-hinh-hoc-voi-descartes-va-cong-chua-elisabeth/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/photos/banner-lich-su-toan-hoc.webp' | relative_url }}" alt="Chuyên mục Lịch sử toán học">
</figure>

Trong toán học, khái niệm *nghịch đảo* xuất hiện ở rất nhiều lĩnh vực khác nhau. Ở số học và đại số, với một phép toán có phần tử trung hòa, phần tử nghịch đảo của một phần tử $a$ là phần tử $a'$ sao cho kết quả thực hiện phép toán giữa $a$ và $a'$ cho ra phần tử trung hòa. Chẳng hạn, trong tập số hữu tỉ $\mathbb{Q}$ với phép nhân, phần tử trung hòa là $1$, và nghịch đảo của $3$ là $\frac{1}{3}$ vì $3 \cdot \frac{1}{3} = 1$. Khái niệm này còn mở rộng cho ma trận vuông khả nghịch, cho các ánh xạ song ánh, và đặc biệt có một phiên bản rất đẹp trong hình học phẳng: **phép nghịch đảo hình học**.

## Phép nghịch đảo hình học

Cho đường tròn $C$ tâm $O$ bán kính $r$ (với $r > 0$). **Phép nghịch đảo** cực $O$, phương tích $k = r^2$ (hay phép nghịch đảo đối với đường tròn $C(O, r)$) là phép biến hình biến mỗi điểm $M \neq O$ thành điểm $M'$ nằm trên tia $OM$ sao cho:

$$OM \cdot OM' = r^2.$$

Phép biến hình này có nhiều tính chất hình học đáng chú ý:

- Tâm $O$ không có ảnh trong mặt phẳng Euclid thông thường (người ta thường bổ sung một "điểm ở vô cực" để làm ảnh của $O$).
- Phép nghịch đảo có tính chất *đối hợp* (tự nghịch đảo): nếu $M'$ là ảnh của $M$ thì $M$ cũng là ảnh của $M'$.
- Các điểm nằm trên đường tròn $C(O, r)$ đều bất biến qua phép nghịch đảo. Miền trong của $C$ (bỏ tâm $O$) biến thành miền ngoài của $C$ và ngược lại.
- Mọi đường thẳng đi qua tâm $O$ (bỏ điểm $O$) đều biến thành chính nó.
- Một đường tròn **không đi qua** $O$ biến thành một đường tròn khác cũng không đi qua $O$.
- Một đường tròn **đi qua** $O$ (bỏ điểm $O$) biến thành một đường thẳng không đi qua $O$, vuông góc với đường kính của đường tròn đó đi qua $O$; ngược lại, một đường thẳng không đi qua $O$ biến thành một đường tròn đi qua $O$ (bỏ điểm $O$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/figures/lsth-hinh-1-nghich-dao.svg' | relative_url }}" alt="Hình 1: Phép nghịch đảo đối với đường tròn C(O, r)">
  <figcaption>Hình 1: Phép nghịch đảo cực $O$, phương tích $r^2$ biến điểm $M$ thành $M'$ sao cho $OM \cdot OM' = r^2$, đồng thời biến đường tròn qua $O$ thành đường thẳng không qua $O$.</figcaption>
</figure>

Nhờ khả năng "duỗi thẳng" các đường tròn đi qua tâm nghịch đảo thành đường thẳng và bảo toàn tính tiếp xúc giữa các đường cong, phép nghịch đảo trở thành công cụ cực kỳ hữu hiệu để giải nhiều bài toán tiếp xúc khó trong hình học phẳng.

## Bài toán ba đường tròn của Descartes và Công chúa Elisabeth

Năm 1643, trong những bức thư trao đổi về toán học và triết học giữa Công chúa Elisabeth (vùng Bohemia) và nhà toán học Pháp René Descartes, hai người đã bàn về một bài toán cổ điển nổi tiếng bắt nguồn từ Apollonius:

> Cho ba đường tròn $C_1, C_2, C_3$ đôi một tiếp xúc ngoài với nhau. Hãy dựng đường tròn thứ tư tiếp xúc với cả ba đường tròn đã cho.

Sử dụng phép nghịch đảo, ta có thể nhìn thấy ngay cấu trúc lời giải một cách trong sáng:

1. Chọn tâm nghịch đảo là tiếp điểm $I$ của hai đường tròn $C_1$ và $C_2$ (với một bán kính nghịch đảo $r > 0$ bất kỳ).
2. Vì $C_1$ và $C_2$ cùng đi qua $I$ và tiếp xúc nhau tại $I$, ảnh của chúng qua phép nghịch đảo tâm $I$ là hai đường thẳng song song $d_1$ và $d_2$ (cùng vuông góc với đường nối tâm của $C_1$ và $C_2$).
3. Đường tròn $C_3$ không đi qua $I$ nhưng tiếp xúc với cả $C_1$ và $C_2$, nên ảnh của nó là một đường tròn $C'_3$ nằm giữa và tiếp xúc với cả hai đường thẳng song song $d_1, d_2$.
4. Bài toán quy về tìm các đường tròn tiếp xúc đồng thời với hai đường thẳng song song $d_1, d_2$ và đường tròn $C'_3$. Dễ thấy có đúng **hai** đường tròn như vậy, gọi là $C'_4$ và $C'_5$, nằm ở hai phía của $C'_3$ trong dải song song giới hạn bởi $d_1$ và $d_2$ (cả hai đều có cùng bán kính với $C'_3$).
5. Thực hiện phép nghịch đảo ngược trở lại (cũng chính là phép nghịch đảo tâm $I$, phương tích $r^2$), hai đường tròn $C'_4$ và $C'_5$ biến thành đúng **hai** đường tròn $C_4$ và $C_5$ cùng tiếp xúc với cả ba đường tròn $C_1, C_2, C_3$: một đường tròn nhỏ nằm lọt vào miền tam giác cong ở giữa ba đường tròn, và một đường tròn lớn bao ngoài cả ba đường tròn đó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/figures/lsth-hinh-2-bon-duong-tron.svg' | relative_url }}" alt="Hình 2: Bốn đường tròn đôi một tiếp xúc nhau (bài toán Descartes)">
  <figcaption>Hình 2: Qua phép nghịch đảo tâm $I$, hai đường tròn $C_1, C_2$ biến thành hai đường thẳng song song, từ đó suy ra tồn tại đúng hai đường tròn $C_4$ (tiếp xúc ngoài ở giữa) và $C_5$ (bao ngoài) tiếp xúc với cả $C_1, C_2, C_3$.</figcaption>
</figure>

## Định lý Descartes và bài thơ của Frederick Soddy

Không chỉ dựng hình, Descartes còn tìm ra hệ thức đại số tuyệt đẹp liên hệ giữa bán kính của bốn đường tròn đôi một tiếp xúc nhau. Nếu gọi bán kính của bốn đường tròn là $r_1, r_2, r_3, r_4$ và đặt độ cong tương ứng là $k_i = \frac{1}{r_i}$ (với quy ước lấy dấu âm nếu đường tròn đó bao ngoài ba đường tròn còn lại, và bằng $0$ nếu đường tròn suy biến thành đường thẳng), thì ta luôn có **định lý Descartes**:

$$2\left(k_1^2 + k_2^2 + k_3^2 + k_4^2\right) = \left(k_1 + k_2 + k_3 + k_4\right)^2.$$

Gần ba thế kỷ sau, vào năm 1936, nhà hóa học người Anh **Frederick Soddy** (người từng đoạt giải Nobel Hóa học năm 1921) tình cờ tìm lại được công thức này và công bố nó trên tạp chí *Nature* dưới dạng một bài thơ vui mang tên *The Kiss Precise* ("Nụ hôn chuẩn xác"). Trong bài thơ, Soddy ví bốn đường tròn đôi một tiếp xúc như bốn vòng tròn "hôn nhau" và diễn đạt gọn ghẽ nội dung định lý bằng vần điệu: bình phương tổng cả bốn độ cong luôn bằng hai lần tổng các bình phương của chúng. Điều thú vị là công thức này không chỉ áp dụng cho đường tròn trên mặt phẳng mà còn được Soddy mở rộng lên không gian ba chiều cho năm mặt cầu đôi một tiếp xúc nhau, và thậm chí cho $n+2$ siêu cầu trong không gian $n$ chiều.
