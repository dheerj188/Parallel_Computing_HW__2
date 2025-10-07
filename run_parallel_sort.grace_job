#!/bin/bash
##ENVIRONMENT SETTINGS; CHANGE WITH CAUTION
#SBATCH --export=NONE                #Do not propagate environment
#SBATCH --get-user-env=L             #Replicate login environment
#
##NECESSARY JOB SPECIFICATIONS
#SBATCH --job-name=JobExample2       #Set the job name to "JobExample2"
#SBATCH --time=0:30:00               #Set the wall clock limit to 6hr and 30min
#SBATCH --nodes=1                    #Request 1 node
#SBATCH --ntasks-per-node=48          #Request 8 tasks/cores per node
#SBATCH --mem=8G                     #Request 8GB per node 
#SBATCH --output=output_parallel.%j      #Send stdout/err to "output.[jobID]" 
#
##OPTIONAL JOB SPECIFICATIONS
##SBATCH --mail-type=ALL              #Send email on all job events
##SBATCH --mail-user=email_address    #Send all emails to email_address 
#
##First Executable Line
#
module load intel         # load Intel software stack 
#

echo "Running Prelimnary tests to determine sorting correctness"
./parallel_sort.exe 4 1
./parallel_sort.exe 4 2
./parallel_sort.exe 4 3
./parallel_sort.exe 20 4
./parallel_sort.exe 24 8
echo "Preliminary tests complete"
echo "Running full suite of tests"

echo "Running k = 12"
./parallel_sort.exe 12 0
./parallel_sort.exe 12 1
./parallel_sort.exe 12 2
./parallel_sort.exe 12 4
./parallel_sort.exe 12 6
./parallel_sort.exe 12 8
./parallel_sort.exe 12 10

echo "Running k = 20"
./parallel_sort.exe 20 0
./parallel_sort.exe 20 1
./parallel_sort.exe 20 2
./parallel_sort.exe 20 4
./parallel_sort.exe 20 6
./parallel_sort.exe 20 8
./parallel_sort.exe 20 10

echo "Running k = 28"
./parallel_sort.exe 28 0
./parallel_sort.exe 28 1
./parallel_sort.exe 28 2
./parallel_sort.exe 28 4
./parallel_sort.exe 28 6
./parallel_sort.exe 28 8
./parallel_sort.exe 28 10
##

