---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 50"
slug: "09-tieng-anh-qua-cac-bai-toan-bai-so-50"
section: "Tiếng Anh qua các bài toán"
author: "Ngô Việt Trung"
issue: 296
month: "02"
year: 2002
magazine_pages: "22"
pages: "22"
lang: vi
permalink: /thtt/296/09-tieng-anh-qua-cac-bai-toan-bai-so-50/
---

**Problem.** A group of $11$ scientists are working on a secret project, the materials of which are kept in a safe. The safe is provided with a number of different locks, and each scientist is given the keys to certain locks. The scientists can open the safe only when a majority of the group is present. How many locks are required and how many keys must each scientist have?

**Solution.** Given any $5$ members of the group, there must be a lock for which none of them has the key. But each of the other $6$ members must have this key since they form a majority of the group. Therefore the number of locks must be at least equal to the number of ways in which $5$ people can be selected out of the $11$ scientists, i.e., the binomial
$$\frac{11!}{5!6!} = 462.$$
*(Bản in ghi nhầm $5!9!$, đúng là $5!6!$.)*

Now let $A$ be one of the scientists. We have just seen that given any set of $5$ scientists selected among from the remaining $10$, there is a lock which they can not open, and that $A$ has a key to this lock. So $A$ has at least a number of keys which equals the binomial
$$\frac{10!}{5!5!} = 252.$$

This lower bound can actually be attained by using $462$ locks, one for each set of $5$ scientists of the group. A majority of the group (with at least $6$ scientists) can always open the safe since for any lock $L$ there are only $5$ scientists not having the keys to $L$.

### Từ mới

| Tiếng Anh | Nghĩa tiếng Việt |
| --- | --- |
| **group** | nhóm, tổ |
| **scientist** | nhà khoa học |
| **secret** | bí mật (tính từ) |
| **project** | chương trình, dự án |
| **material** | tài liệu, vật liệu |
| **keep** | giữ gìn (động từ) |
| **safe** | két sắt |
| **provide** | cung cấp (động từ) |
| **lock** | ổ khoá |
| **key** | chìa khoá |
| **majority** | đa số |
| **present** | có mặt (tính từ) |
| **require** | đòi hỏi, cần đến (động từ) |
| **select** | lựa chọn, tuyển chọn (động từ) |
| **binomial** | nhị thức |
| **low** | thấp, dưới |
| **bound** | chặn, giới hạn |
| **actually** | thực sự (phó từ) |
| **attain** | đạt được (động từ) |
